"""Read quiescent original or losslessly archived simulation histories.

Gzip histories are restored in memory to avoid doubling their disk footprint.
The archive manifest commits the exact original HDF5 bytes, not a repacked file.
"""
from contextlib import contextmanager
from pathlib import Path
import gzip, hashlib, io, json
import h5py


def refuse_live_writer(folder):
    folder = Path(folder).resolve()
    for proc in Path('/proc').iterdir():
        if not proc.name.isdigit():
            continue
        try:
            if ((proc / 'comm').read_text().strip() == 'ISHTAR'
                    and (proc / 'cwd').resolve() == folder):
                raise RuntimeError('Refusing live HDF5 read: wait for simulation exit')
        except OSError:
            pass


def archive_manifest(path):
    manifest = json.loads(path.with_suffix('.h5.archive.json').read_text())
    if manifest['original_name'] != path.name or not manifest['verified_full_decompression']:
        raise ValueError('Invalid history archive manifest')
    return manifest


def history_digest(path):
    path = Path(path)
    refuse_live_writer(path.parent)
    h = hashlib.sha256()
    count = 0
    opener = path.open('rb') if path.exists() else gzip.open(path.with_suffix('.h5.gz'), 'rb')
    with opener as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
            count += len(block)
    if not path.exists():
        m = archive_manifest(path)
        if h.hexdigest() != m['original_sha256'] or count != m['original_bytes']:
            raise ValueError('History archive does not recover the recorded original bytes')
    return h.hexdigest()


@contextmanager
def open_history(path):
    path = Path(path)
    refuse_live_writer(path.parent)
    if path.exists():
        with h5py.File(path, 'r') as f:
            yield f
    else:
        m = archive_manifest(path)
        with gzip.open(path.with_suffix('.h5.gz'), 'rb') as f:
            data = f.read()
        if (len(data) != m['original_bytes']
                or hashlib.sha256(data).hexdigest() != m['original_sha256']):
            raise ValueError('History archive integrity mismatch')
        with io.BytesIO(data) as stream:
            del data
            with h5py.File(stream, 'r') as f:
                yield f
