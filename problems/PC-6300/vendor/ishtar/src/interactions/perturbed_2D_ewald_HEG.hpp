#pragma once
#include <array>
#include <memory>


// ###############################################################################################
// ############## PBC with COULOMB EWALD interaction 2D -> homogeneous electron gas ##############
// ###############################################################################################

class perturbed_2D_ewald_HEG
{
public:
    // Return the "artificial" repulsive pair potential for the Bogoliubov inequality
    double Repulsion(Bead* a, Bead* b){ return 0.0; };
    void Repulsive_force(Bead* a, Bead* b, std::vector<double>* force) { };

    // Set pointer to the set of system parameters (beta, epsilon, etc.)
    void init( Parameters* new_p );

    // Returns the value of the external potential on bead a
    double ext_pot(Bead* a);

    // Returns value of Coulomb interaction between beads a and b
    double pair_interaction(Bead* a, Bead* b);
    double pair_interaction_reference(Bead* a, Bead* b);
    double pair_interaction_regrouped(Bead* a, Bead* b);
    double regular_part(double dx,double dy);
    void initialize_table();

    // Returns distance between beads a and b
    double distance(Bead* a, Bead* b);

    // Returns distance_sq between beads a and b
    double distance_sq(Bead* a, Bead *b);

    // Writes the force of bead b on bead a into vector force
    void pair_force_on_a(Bead* a, Bead* b, std::vector<double>* force);

    // Writes the ext. force on bead a into vector force
    void ext_force_on_a(Bead* a, std::vector<double>* force);

    // Returns the free particle density matrix between Beads a and b
    double rho(Bead* a, Bead* b, double scale);

    // Return an adjusted coordinate, e.g. for PBC. -> identity for HO system
    double adjust_coordinate(double coord);

    // Return the spatial difference between two positions within the simulation cell
    double get_diff(double a, double b);





    // Calculate the Madelung constant
    double get_madelung_constant(double tol, int* max_it, double kappa, int max_index);





    // Calculate the interaction energy between two beads to find optimum kappa value
    double Ewald_pair(Bead* a, Bead* b, double tol, int* max_it, double kappa, int max_index);

    // modified Ewald pair interaction with a specified r_index:
    double Ewald_pair_index(Bead* a, Bead* b, int cnt);

    // Calculate the Ewald force between two beads to find the optimum kappa value
    double Ewald_force(Bead* a, Bead* b, double tol, int* max_it, double kappa, int max_index);
    double Ewald_force_cnt(Bead* a, Bead* b, double tol, int* max_it, double kappa, int max_index);


	// Return the pair-action compotent of the total action. Zero in this case
	std::vector<double> pair_action( Bead* A_0, Bead* A_1, Bead* B_0, Bead* B_1 ){ std::vector result{0.0,0.0,0.0,0.0}; return result; }


	// Return the "pair-action" of two beads of the same particle with the external potential
	std::vector<double> ext_pot_action( Bead* A_0, Bead* A_1 ){ std::vector result{0.0,0.0}; return result; }






    double double_ensemble_pair_interaction( Bead* a, Bead* b );
    double double_ensemble_ext_pot( Bead* a ){ return yakub_const; }



private:


    // Pointer to the Parameters
    Parameters* p;


    int N_tot; // total number of particles in the system;
    std::vector<double> reciprocal_weights;
    static constexpr int table_M=512;
    static constexpr int table_side=table_M+4;
    static constexpr double table_h=0.5/table_M;
    std::shared_ptr<const std::vector<double>> regular_table;


    double yakub_rm;
    double yakub_const;
    double yk_inv_cube;
    double yk_last;





};





double perturbed_2D_ewald_HEG::double_ensemble_pair_interaction( Bead* a, Bead* b )
{

    std::cout << "Unexpected error: 2D Ewald HEG currently not compatible with the double ensemble!" << std::endl;
    exit(1);

    return 0.0;
}








void perturbed_2D_ewald_HEG::init( Parameters* new_p )
{
    p = new_p;

    N_tot = p->N_tot;
    const int K=p->k_index;
    reciprocal_weights.assign((K+1)*(K+1),0.0);
    for(int i=0;i<=K;i++) for(int j=0;j<=K;j++) {
        if(i==0 && j==0) continue;
        const double r=std::sqrt(double(i*i+j*j));
        reciprocal_weights[i*(K+1)+j]=(i?2:1)*(j?2:1)*std::erfc(pi*r/p->kappa_int)/r;
    }
    initialize_table();
}



// Handle the PBC
double perturbed_2D_ewald_HEG::adjust_coordinate(double coord)
{
    while( coord < 0.0 )
    {
        coord += p->length;
    }
    while( coord > p->length )
    {
        coord -= p->length;
    }
    return coord;
}




double perturbed_2D_ewald_HEG::rho(Bead* a, Bead* b, double scale)
{


    double delta_tau = p->epsilon * scale; // Obtain the imaginary time step between beads a and b

    double lambda_sq =  2.0 * pi * delta_tau; // thermal wavelength squared from timestep delta_tau;

    double norm = pow( sqrt(lambda_sq), p->dim ); // Calculate the normalization of rho(...)
// 	double norm = 1.0;

    double ans = 0.0; // init the sum over all images

    Bead image_bead;

    // Loops over 2*n_boxes+1 images in each dimension
    for(int iX=-(*p).n_boxes;iX<(*p).n_boxes+1;iX++)
    {
        for(int iY=-(*p).n_boxes;iY<(*p).n_boxes+1;iY++)
        {


                double my_x = (*b).get_coord(0) + iX*(*p).length;
                double my_y = (*b).get_coord(1) + iY*(*p).length;

                double delta_x = (*a).get_coord(0) - my_x;
                double delta_y = (*a).get_coord(1) - my_y;


                double delta_r_sq = delta_x*delta_x + delta_y*delta_y;

                ans += exp( -pi * delta_r_sq / lambda_sq );

        } // end iY

    } // end iX

    return ans / norm;

}



// External potential is Madelung contribution; potentially also external harmonic perturbation
double perturbed_2D_ewald_HEG::ext_pot(Bead* a)
{
    double x_a = (*a).get_coord( 0 );
    double y_a = (*a).get_coord( 1 );


    double cos_arg =  ( 2.0*pi/p->length * ( p->pq_x*x_a  + p->pq_y*y_a  ) );
    double cos_arg2 = ( 2.0*pi/p->length * ( p->pq_x2*x_a + p->pq_y2*y_a ) );
    double cos_arg3 = ( 2.0*pi/p->length * ( p->pq_x3*x_a + p->pq_y3*y_a ) );


    return 0.50*p->madelung/p->length + 2.0*( cos( cos_arg )*(*p).vq + cos( cos_arg2 )*p->vq2 + cos( cos_arg3 )*p->vq3 );
}


// There is no external force
void perturbed_2D_ewald_HEG::ext_force_on_a(Bead* a, std::vector<double>* force)
{

    double x_a = (*a).get_coord( 0 );
    double y_a = (*a).get_coord( 1 );


    double pre_factor = 2.0*(*p).vq;
    double tpl = 2.0*pi/(*p).length;

    double pre_factor2 = 2.0*p->vq2;
    double pre_factor3 = 2.0*p->vq3;



    (*force)[0] = pre_factor * tpl * (*p).pq_x * sin( tpl * (*p).pq_x * x_a );
    (*force)[1] = pre_factor * tpl * (*p).pq_y * sin( tpl * (*p).pq_y * y_a );

    (*force)[0] += pre_factor2 * tpl * p->pq_x2 * sin( tpl * p->pq_x2 * x_a );
    (*force)[1] += pre_factor2 * tpl * p->pq_y2 * sin( tpl * p->pq_y2 * y_a );

    (*force)[0] += pre_factor3 * tpl * p->pq_x3 * sin( tpl * p->pq_x3 * x_a );
    (*force)[1] += pre_factor3 * tpl * p->pq_y3 * sin( tpl * p->pq_y3 * y_a );

}


// We measure the direct distance, not the closest to the next image.
// ### Is this functional actually used somewhere?!
double perturbed_2D_ewald_HEG::get_diff(double a, double b)
{
    double tmp = a - b;

    return tmp;
}




double perturbed_2D_ewald_HEG::distance_sq(Bead* a, Bead* b)
{
    double ans = 0.0;
    for(int i=0;i<(*p).dim;i++)
    {

        double tmp = (*a).get_coord(i) - (*b).get_coord(i);
        while( tmp > (*p).length*0.5 )
        {
            tmp = tmp - (*p).length;
        }
        while( tmp < -(*p).length*0.5 )
        {
            tmp = tmp + (*p).length;
        }


        ans += tmp * tmp;
    }
    return ans;
}



double perturbed_2D_ewald_HEG::distance(Bead* a, Bead* b)
{
    return sqrt( distance_sq(a, b) );
}









// Ewald summation part


// Calculate the entire Madelung constant and set number of required iterations:
double perturbed_2D_ewald_HEG::get_madelung_constant( double tol, int* max_it, double kappa, int max_index )
{
    double ans = 0.0;
    double last_ans = 1000.0;

    int cnt = 0; // number of iterations

    double inverse_length = 1.0 / (*p).length;
    double kappa_sq = kappa*kappa;

    while( fabs( (ans-last_ans)/last_ans ) > tol ) // increase number of boxes in real space until changes become smaller than tol
    {
        cnt++;
        last_ans = ans;
        ans = 0.0;

        if( cnt == max_index )
        {
            (*max_it) = max_index;
            return last_ans;
        }

        double ans_r = 0.0;
        double ans_k = 0.0;

        for(int nx=-cnt;nx<cnt+1;nx++)
        {



            for(int ny=-cnt;ny<cnt+1;ny++)
            {

                double n_sq = double(nx*nx + ny*ny);
                double n_abs = sqrt( n_sq );


                // Do not include the zero G-vector
                if( !( ( nx == 0 ) && ( ny == 0 ) ) )
                {
                    ans_r += erfc( kappa*n_abs )/n_abs;
                    ans_k += erfc( pi*n_abs/kappa )/n_abs;


                } // end zero vector cond.



            } // end loop ny

        } // end loop nx


        ans = ans_k + ans_r - 2.0*sqrt(pi)/kappa - 2.0*kappa/sqrt(pi);


    } // end of convergence condition


    // Set the maximum index number
    (*max_it) = cnt-1;

    // Return reciprocal part of Madelung const:
    return ans;

}










void perturbed_2D_ewald_HEG::pair_force_on_a(Bead* a, Bead* b, std::vector<double>* force)
{


    (*force)[0] = 0.0;
    (*force)[1] = 0.0;

    std::cout << "Achtung! Force for 2D HEG not implemented at the moment!!!\n";
}



// PC-6300: interpolate only the smooth Ewald remainder; keep 1/r exact.
// A separate derivative bound is given in ewald_interpolation_bound.md.
double perturbed_2D_ewald_HEG::regular_part(double dx,double dy)
{
    const int K=p->k_index;
    double rk=0,rr=0;
    std::array<double,65>cx,cy;
    for(int k=0;k<=K;k++) { cx[k]=std::cos(2*pi*k*dx);cy[k]=std::cos(2*pi*k*dy); }
    for(int i=0;i<=K;i++) for(int j=0;j<=K;j++)
        rk+=reciprocal_weights[i*(K+1)+j]*cx[i]*cy[j];
    const double r0=std::sqrt(dx*dx+dy*dy);
    rr = r0>0 ? -std::erf(p->kappa_int*r0)/r0 : -2*p->kappa_int/std::sqrt(pi);
    const int maxr=1+int(p->r_index/4);
    const double cutoff=0.25*p->r_index;
    for(int i=-maxr;i<=maxr;i++)for(int j=-maxr;j<=maxr;j++) {
        if(i==0 && j==0) continue;
        const double x=dx+i,y=dy+j,r=std::sqrt(x*x+y*y);
        if(r<=cutoff)rr+=std::erfc(r*p->kappa_int)/r;
    }
    return rk+rr-2*std::sqrt(pi)/p->kappa_int;
}
void perturbed_2D_ewald_HEG::initialize_table()
{
    regular_table.reset();
    // Table error bound applies to these tightly converged Ewald parameters.
    // Other parameter choices retain the original algebraic implementation.
    if(std::abs(p->kappa_int-std::sqrt(pi))>1e-12 || p->k_index!=6 || p->r_index!=20)return;
    static const auto cached = [this](){
        auto table=std::make_shared<std::vector<double>>(table_side*table_side);
        for(int i=0;i<table_side;i++)for(int j=0;j<table_side;j++)
            (*table)[i*table_side+j]=regular_part((i-1)*table_h,(j-1)*table_h);
        return table;
    }();
    regular_table=cached;
}
double perturbed_2D_ewald_HEG::pair_interaction(Bead* a, Bead* b)
{
    if(!regular_table)return pair_interaction_regrouped(a,b);
    double dx=(a->get_coord(0)-b->get_coord(0))/p->length;
    double dy=(a->get_coord(1)-b->get_coord(1))/p->length;
    dx=std::abs(dx-std::round(dx));dy=std::abs(dy-std::round(dy));
    const double ux=dx/table_h,uy=dy/table_h;
    const int ix=std::min(int(ux),table_M-1),iy=std::min(int(uy),table_M-1);
    const double tx=ux-ix,ty=uy-iy;
    std::array<double,4>wx={-tx*(tx-1)*(tx-2)/6,(tx+1)*(tx-1)*(tx-2)/2,-(tx+1)*tx*(tx-2)/2,(tx+1)*tx*(tx-1)/6};
    std::array<double,4>wy={-ty*(ty-1)*(ty-2)/6,(ty+1)*(ty-1)*(ty-2)/2,-(ty+1)*ty*(ty-2)/2,(ty+1)*ty*(ty-1)/6};
    double reg=0;
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)reg+=wx[i]*wy[j]*(*regular_table)[(ix+i)*table_side+iy+j];
    return (1/std::sqrt(dx*dx+dy*dy)+reg)/p->length;
}

// PC-6300 exact algebraic regrouping of the reciprocal Ewald sum.
// Both signed wavevectors are paired; real-space summation is unchanged.
double perturbed_2D_ewald_HEG::pair_interaction_regrouped(Bead* a, Bead* b)
{
    const int K=p->k_index;
    if(K>64) return pair_interaction_reference(a,b);
    const double dx=(a->get_coord(0)-b->get_coord(0))/p->length;
    const double dy=(a->get_coord(1)-b->get_coord(1))/p->length;
    std::array<double,65> cx,cy;
    for(int k=0;k<=K;k++) { cx[k]=std::cos(2*pi*k*dx); cy[k]=std::cos(2*pi*k*dy); }
    double rk=0,rr=0;
    for(int i=0;i<=K;i++) for(int j=0;j<=K;j++)
        rk+=reciprocal_weights[i*(K+1)+j]*cx[i]*cy[j];
    const int maxr=1+int(p->r_index/4);
    const double cutoff=0.25*p->r_index;
    for(int i=-maxr;i<=maxr;i++) for(int j=-maxr;j<=maxr;j++) {
        const double x=dx+i,y=dy+j;
        const double r=std::sqrt(x*x+y*y);
        if(r<=cutoff) rr+=std::erfc(r*p->kappa_int)/r;
    }
    return (rk+rr-2*std::sqrt(pi)/p->kappa_int)/p->length;
}

double perturbed_2D_ewald_HEG::pair_interaction_reference(Bead* a, Bead* b)
{



    double ans_r = 0.0;
    double ans_k = 0.0;

    double kappa = p->kappa_int;

    double dx = (a->get_coord(0) - b->get_coord(0))/p->length;  // for the 2D HEG, we do everything in reduced units!
    double dy = (a->get_coord(1) - b->get_coord(1))/p->length;


    // Evaluate the sum in reciprocal space:
    for(int iX=-p->k_index;iX<p->k_index+1;iX++)
    {

        for(int iY=-p->k_index;iY<p->k_index+1;iY++)
        {

            if( ( iX != 0 ) || ( iY != 0 ) )
            {

                double product = iX*dx + iY*dy;
                double n_sq = double( iX*iX + iY*iY );
                double n_abs = sqrt( n_sq );

                ans_k += cos(2.0*pi*product) * erfc( pi*n_abs/kappa ) / n_abs;
            }


        } // end loop iY

    } // end loop iX




    int max_r = 1+int( p->r_index/4 );
    double cutoff = p->r_index * 0.250;

    // Evaluate the sum in real space:
    for(int iX=-max_r;iX<max_r+1;iX++)
    {
        double x = dx + iX;

        for(int iY=-max_r;iY<max_r+1;iY++)
        {
            double y = dy + iY;

            double r_abs = sqrt( x*x + y*y );

            if( r_abs <= cutoff ) ans_r += erfc( r_abs*kappa ) / r_abs;

        } // end loop iY

    } // end loop iX


    double ans = ans_k + ans_r - 2.0*sqrt(pi)/kappa;

    return ans/p->length;

}



double perturbed_2D_ewald_HEG::Ewald_pair_index( Bead* a, Bead* b, int cnt )
{
    double ans = 0.0;

    std::cout << "-------Achtung: Ewald_pair_index currently not implemented for perturbed_2D_ewald_HEG!\n";


    return ans;

}











double perturbed_2D_ewald_HEG::Ewald_pair( Bead* a, Bead* b, double tol, int* max_it, double kappa, int max_index )
{
    double ans = 0.0;

    std::cout << "-------Achtung: Ewald_pair ...(max_index)... not implemented for perturbed_2D_ewald_HEG!\n";


    // Return the Ewald pair interaction
    return ans;


}










double perturbed_2D_ewald_HEG::Ewald_force(Bead* a, Bead* b, double tol, int* max_it, double kappa, int max_index)
{


    std::cout << "****Achtung: No 2D Ewald force to be found here!\n";

    return 0.0;


}











double perturbed_2D_ewald_HEG::Ewald_force_cnt(Bead* a, Bead* b, double tol, int* max_it, double kappa, int max_index)
{



    std::cout << "****Achtung: No 2D Ewald_force_cnt to be found here!\n";

    return 0.0;



}



















































