"""Writes pocket_fsr.hlsl (AMD FSR 1, the EASU pass) and pocket_nis.hlsl (NVIDIA Image Scaling, NVScaler) for the upscaler materials.
Both are ports of the vendors' MIT-licensed shaders in vendor/, changed to run per picture, with see-through edges."""
import re
lic=lambda f: '\n'.join('// '+l.lstrip('/ ').rstrip() for l in open('vendor/'+f,encoding='utf-8-sig').read().splitlines())
head="""uint w_, h_; Tex.GetDimensions(w_, h_);
float2 p = UV + 0.5 * float2(w_, h_);
float2 fw = max(abs(ddx(p)) + abs(ddy(p)), 1e-4);
if (max(fw.x, fw.y) > 0.8)
{   // drawn near or below its real size: average what falls under this pixel
    float4 a = 0;
    for (int j = 0; j < 3; j++) for (int i = 0; i < 3; i++) { float4 t = Tex.Load(int3(int2(floor(p + fw * (float2(i, j) - 1.0) / 3.0)), 0)); a += float4(t.rgb * t.a, t.a); }
    return float4(a.rgb / max(a.a, 1e-4), a.a / 9.0);
}
float2 pp = p - 0.5; int2 o = int2(floor(pp)); pp -= float2(o); int2 lim = int2(w_, h_) - 1;
int2 own = clamp(int2(floor(p)), 0, lim);
if (Tex.Load(int3(own, 0)).a < 0.01)
{   // an empty spot next to a sheet's frame line must not pick up the neighboring frame (frames sit on a grid of 8)
    float near = 0;
    for (int v = 0; v < 2; v++) for (int u = 0; u < 2; u++) { int2 q = clamp(o + int2(u, v), 0, lim); if (all((q >> 3) == (own >> 3))) near = max(near, Tex.Load(int3(q, 0)).a); }
    if (near < 0.01) return 0;
}
"""
body_fsr=head+"""// both work on screen-like (not linear) colors; premultiplied so hidden colors never leak into outlines
struct Z {
 static float4 c(float4 t) { return float4(sqrt(saturate(t.rgb)) * t.a, t.a); }
 static float l(float4 c) { return c.b * 0.5 + (c.r * 0.5 + c.g) + c.a; }   // alpha counts as an edge too
 static void addTap(inout float4 aC, inout float aW, float2 off, float2 dir, float2 len, float lob, float clp, float4 c) {
  float2 v = float2(off.x * dir.x + off.y * dir.y, off.x * -dir.y + off.y * dir.x) * len;
  float d2 = min(v.x * v.x + v.y * v.y, clp), wB = 2.0 / 5.0 * d2 - 1.0, wA = lob * d2 - 1.0;
  wB *= wB; wA *= wA; wB = 25.0 / 16.0 * wB - (25.0 / 16.0 - 1.0);
  float w = wB * wA; aC += c * w; aW += w; }
 static void grad(inout float2 dir, inout float len, float w, float lA, float lB, float lC, float lD, float lE) {
  float dirX = lD - lB, lenX = saturate(abs(dirX) / max(max(abs(lD - lC), abs(lC - lB)), 1e-5)); dir.x += dirX * w; len += lenX * lenX * w;
  float dirY = lE - lA, lenY = saturate(abs(dirY) / max(max(abs(lE - lC), abs(lC - lA)), 1e-5)); dir.y += dirY * w; len += lenY * lenY * w; }
};
#define T(X,Y) Z::c(Tex.Load(int3(clamp(o + int2(X,Y), 0, lim), 0)))
float4 b = T(0,-1), c = T(1,-1), e = T(-1,0), f = T(0,0), g = T(1,0), h = T(2,0), i = T(-1,1), j = T(0,1), k = T(1,1), l = T(2,1), n = T(0,2), q = T(1,2);
#undef T
float bL = Z::l(b), cL = Z::l(c), eL = Z::l(e), fL = Z::l(f), gL = Z::l(g), hL = Z::l(h), iL = Z::l(i), jL = Z::l(j), kL = Z::l(k), lL = Z::l(l), nL = Z::l(n), oL = Z::l(q);
float2 dir = 0; float len = 0;
Z::grad(dir, len, (1 - pp.x) * (1 - pp.y), bL, eL, fL, gL, jL);
Z::grad(dir, len, pp.x * (1 - pp.y), cL, fL, gL, hL, kL);
Z::grad(dir, len, (1 - pp.x) * pp.y, fL, iL, jL, kL, nL);
Z::grad(dir, len, pp.x * pp.y, gL, jL, kL, lL, oL);
float dirR = dot(dir, dir); bool zro = dirR < 1.0 / 32768.0;
dirR = zro ? 1.0 : rsqrt(dirR); dir.x = zro ? 1.0 : dir.x; dir *= dirR;
len *= 0.5; len *= len;
float stretch = dot(dir, dir) / max(abs(dir.x), abs(dir.y));
float2 len2 = float2(1.0 + (stretch - 1.0) * len, 1.0 - 0.5 * len);
float lob = 0.5 + (1.0 / 4.0 - 0.04 - 0.5) * len, clp = 1.0 / lob;
float4 lo = min(min(f, g), min(j, k)), hi = max(max(f, g), max(j, k)), aC = 0; float aW = 0;
"""+'\n'.join('Z::addTap(aC, aW, float2(%d,%d) - pp, dir, len2, lob, clp, %s);'%(x,y,v) for x,y,v in ((0,-1,'b'),(1,-1,'c'),(-1,1,'i'),(0,1,'j'),(0,0,'f'),(-1,0,'e'),(1,1,'k'),(2,1,'l'),(2,0,'h'),(1,0,'g'),(1,2,'q'),(0,2,'n')))+"""
float4 r = clamp(aC / aW, lo, hi); float3 col = saturate(r.rgb / max(r.a, 1e-4));
return float4(col * col, saturate(r.a));
"""
cfg=open('vendor/NIS_Config.h').read()
def table(name):
    t=cfg[cfg.index(name+'[kPhaseCount]'):]; t=t[:t.index('};')]; rows=re.findall(r'\{([^{}]+)\}',t); assert len(rows)==64,len(rows)
    return ', '.join(', '.join('%g'%float(v.strip().rstrip('f')) for v in r.split(',')[:6]) for r in rows)
src=open('vendor/NIS_Scaler.h').read()
def func(sig):                                                        # one function, whole, as NVIDIA wrote it
    i=src.index(sig); j=src.index('{',i); d=0
    for k in range(j,len(src)):
        d+=(src[k]=='{')-(src[k]=='}')
        if d==0: return src[i:k+1]
edge=func('NVF4 GetEdgeMap(NVF p[4][4]'); edge='NVF4 GetEdgeMap(NVF p[4][4], NVI i, NVI j)\n'+edge[edge.index('{'):]
sl=.0; K=dict(kDetectRatio=2*1127/1024,kDetectThres=64/1024,kMinContrastRatio=2.0,kRatioNorm=1/8,kContrastBoost=1.0,kEps=1/255,kSharpStartY=.45,kSharpScaleY=1/.45,kSharpStrengthMin=.4,kSharpStrengthScale=1.2,kSharpLimitMin=.14,kSharpLimitScale=.36)   # NVScalerUpdateConfig at sharpness 0.5
nis=[edge]+[func(x) for x in ('NVF CalcLTI(','NVF4 GetInterpEdgeMap(','NVF EvalPoly6(','NVF FilterNormal(','NVF AddDirFilters(')]
code='\n'.join('static '+f for f in nis)
code=re.sub(r'shCoefScaler\[(\w+)\]\[(\w+)\]',r'CS(\1,\2)',code); code=re.sub(r'shCoefUSM\[(\w+)\]\[(\w+)\]',r'CU(\1,\2)',code); assert 'shCoef' not in code
for a,b in [('NIS_UNROLL',''),('NIS_SCALE_FLOAT','1.0'),('kPhaseCount','64'),('NVF4','float4'),('NVF','float'),('NVI','int'),('NVB','bool')]+[(k,'(%.7f)'%v) for k,v in K.items()]: code=re.sub(r'\b%s\b'%a,b,code)
body_nis=head+"struct Z {\nstatic float CS(int a, int b) { const float t[384] = { "+table('coef_scale')+" }; return t[clamp(a, 0, 63) * 6 + b]; }\nstatic float CU(int a, int b) { const float t[384] = { "+table('coef_usm')+" }; return t[clamp(a, 0, 63) * 6 + b]; }\n"+code+"""
static float scale(float p[6][6], float2 f) {
 float q[4][4]; for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) q[i][j] = p[i + 1][j + 1];
 float4 edge[2][2]; edge[0][0] = GetEdgeMap(q, 0, 0); edge[0][1] = GetEdgeMap(q, 0, 1); edge[1][0] = GetEdgeMap(q, 1, 0); edge[1][1] = GetEdgeMap(q, 1, 1);
 float4 w = GetInterpEdgeMap(edge, f.x, f.y); int fx = int(f.x * 64), fy = int(f.y * 64);
 return FilterNormal(p, fx, fy) * (1.0 - w.x - w.y - w.z - w.w) + AddDirFilters(p, f.x, f.y, fx, fy, w); }
};
float Y[6][6], A[6][6]; float4 m[2][2]; bool solid = true;
for (int i = 0; i < 6; i++) for (int j = 0; j < 6; j++) {
 float4 t = Tex.Load(int3(clamp(o + int2(j - 2, i - 2), 0, lim), 0)); t.rgb = sqrt(saturate(t.rgb)) * t.a;
 Y[i][j] = dot(t.rgb, float3(0.2126, 0.7152, 0.0722)); A[i][j] = t.a; solid = solid && t.a > 0.999;
 if (i > 1 && i < 4 && j > 1 && j < 4) m[i - 2][j - 2] = t; }
float4 r = lerp(lerp(m[0][0], m[0][1], pp.x), lerp(m[1][0], m[1][1], pp.x), pp.y);
float al = 1.0; if (!solid) al = saturate(Z::scale(A, pp));
float3 col = r.rgb / max(r.a, 1e-4);
float y = Z::scale(Y, pp) / max(al, 0.05);
if (al < 0.05) y = dot(col, float3(0.2126, 0.7152, 0.0722));
col = saturate(col + y - dot(col, float3(0.2126, 0.7152, 0.0722)));
return float4(col * col, al);
"""
open('pocket_fsr.hlsl','w').write('// AMD FidelityFX Super Resolution 1.0 (EASU), ported for this game.\n'+lic('fsr_license.txt')+'\n'+body_fsr)
open('pocket_nis.hlsl','w').write('// NVIDIA Image Scaling SDK (NVScaler), ported for this game.\n'+lic('nis_license.txt')+'\n'+body_nis)
open('THIRD_PARTY.txt','w').write('Bodega Beasts includes changed versions of these open-source upscalers.\n\nAMD FidelityFX Super Resolution 1.0\n'+open('vendor/fsr_license.txt').read().strip()+'\n\nNVIDIA Image Scaling SDK\n'+'\n'.join(l.lstrip('/ ').rstrip() for l in open('vendor/nis_license.txt').read().splitlines())+'\n')
