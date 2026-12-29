"""Texture nhieu lap lai 1024: R=dam lon, G=vet am moc, B=hat min."""
import bpy, numpy as np
from pathlib import Path
R = Path(__file__).resolve().parent.parent; N = 1024; rng = np.random.default_rng(4)
def oct_(k):
    g = rng.random((k, k)); t = np.arange(N)*k/N; i = t.astype(int); f = t-i; f = f*f*(3-2*f); j = (i+1) % k; a = g[np.ix_(i, i)]; b = g[np.ix_(i, j)]; c = g[np.ix_(j, i)]; d = g[np.ix_(j, j)]; fx = f[None, :]; fy = f[:, None]; return (a*(1-fx)+b*fx)*(1-fy)+(c*(1-fx)+d*fx)*fy
def fbm(k, n, p=.55): s = sum(oct_(k*2**i)*p**i for i in range(n) if k*2**i <= N); s -= s.mean(); return np.clip(.5+s/(s.std()*5.2), 0, 1)
A = np.stack([fbm(8, 7), fbm(6, 7, .6), fbm(128, 3, .8), np.ones((N, N))], -1).astype(np.float32); im = bpy.data.images.new('nhieu', N, N, alpha=False); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(A.ravel()); im.filepath_raw = str(R/'build/tex/T_Nhieu.png'); im.file_format = 'PNG'; im.save(); print('OK')
