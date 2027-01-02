"""maya_cpu.py <clone of MayaResearch/maya2-native>: lets the open voice model (Apache-2.0) run on a computer without a graphics card: plain loops in place of recorded graphs."""
import sys,re,glob,os
R=sys.argv[1]
def ed(f,*P):
    p=f'{R}/{f}';s=open(p).read()
    for a,b in P:
        assert a in s,(f,a[:70]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('maya3/engine.py',('attention="triton", use_graphs=cfg.use_graphs','attention="gather", use_graphs=False'),('fuse_rope=cfg.fuse_rope','fuse_rope=False'),('depth_dtype: str = "fp16"','depth_dtype: str = "fp32"'),('fused_depth: bool = True','fused_depth: bool = False'))
s=open(f'{R}/serve/fast_depth.py').read();a=s.index("        stream = torch.cuda.Stream()");b=s.index("        self.graphs[bucket] = s\n");s=s[:a]+s[b:];s=s.replace("        s['graph'].replay()","        s['codes'], s['feedback'] = self._fn(s['slots_idx'], s['h'], s['cb0'])");open(f'{R}/serve/fast_depth.py','w').write(s)
s=open(f'{R}/serve/fast_codec.py').read();a=s.index("        side = torch.cuda.Stream(");b=s.index("        if self.samples_per_frame is None:\n            self.samples_per_frame = bucket.out");s=s[:a]+"        bucket.out = self._forward(bucket.slots, bucket.codes)\n"+s[b:];s=s.replace("        bucket.graph.replay()\n","        bucket.out = self._forward(bucket.slots, bucket.codes)\n");open(f'{R}/serve/fast_codec.py','w').write(s)
s=open(f'{R}/serve/fast_depth_kernels.py').read();a=s.index("def row_exponential");s=s[:a]+"def row_exponential(B, V, seeds, ctrs, level=0):\n    return torch.empty(B, V, dtype=torch.float32).exponential_(1).clamp_min(1e-12)\n";open(f'{R}/serve/fast_depth_kernels.py','w').write(s)
for f in glob.glob(R+'/**/*.py',recursive=True):
    if '/tests/' in f:continue
    s=o=open(f).read();s=re.sub(r'(["\'])cuda(:0)?\1','"cpu"',s).replace('.cuda()','.cpu()').replace('.pin_memory()','').replace('torch.bfloat16','torch.float32')
    if s!=o:open(f,'w').write(s)
print('ready for a plain processor')
