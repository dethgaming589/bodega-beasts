// Edge-aware pixel-art upscaler, written for this game after the published xBR rules: corners of each texel are cut along
// the diagonals that the 21 texels around it suggest.  UV counts texels from the middle of the sheet.
uint w_, h_; Tex.GetDimensions(w_, h_);
float2 p = UV + 0.5 * float2(w_, h_);
float2 fw = max(abs(ddx(p)) + abs(ddy(p)), 1e-4);
int2 o = int2(floor(p)); float2 f = p - float2(o);
#define LD(X,Y) Tex.Load(int3(o + int2(X,Y), 0))
float4 E = LD(0,0);
if (max(fw.x, fw.y) > 0.8)
{   // drawn near or below its real size: average what falls under this pixel
    float4 a = 0; 
    for (int j = 0; j < 3; j++) for (int i = 0; i < 3; i++) { float4 t = Tex.Load(int3(int2(floor(p + fw * (float2(i, j) - 1.0) / 3.0)), 0)); a += float4(t.rgb * t.a, t.a); }
    return float4(a.rgb / max(a.a, 1e-4), a.a / 9.0);
}
struct L { static float y(float4 c) { return dot(sqrt(saturate(c.rgb)), float3(14.35, 28.18, 5.47)) * c.a + 40.0 * c.a; } 
  static float4 d(float4 a, float4 b) { return abs(a - b); } static bool4 eq(float4 a, float4 b) { return abs(a - b) < 7.0; }
  static float4 wd(float4 a, float4 b, float4 c, float4 d_, float4 e, float4 f, float4 g, float4 h) { return d(a,b) + d(a,c) + d(d_,e) + d(d_,f) + 4.0 * d(g,h); } };
float4 B = LD(0,-1), D = LD(-1,0), F = LD(1,0), H = LD(0,1);
float4 b = float4(L::y(B), L::y(D), L::y(H), L::y(F));
float4 c = float4(L::y(LD(1,-1)), L::y(LD(-1,-1)), L::y(LD(-1,1)), L::y(LD(1,1)));
float4 e = L::y(E).xxxx, d = b.yzwx, ff = b.wxyz, g = c.zwxy, h = b.zwxy, i = c.wxyz;
float4 i4 = float4(L::y(LD(2,1)), L::y(LD(1,-2)), L::y(LD(-2,-1)), L::y(LD(-1,2)));
float4 i5 = float4(L::y(LD(1,2)), L::y(LD(2,-1)), L::y(LD(-1,-2)), L::y(LD(-2,1)));
float4 h5 = float4(L::y(LD(0,2)), L::y(LD(2,0)), L::y(LD(0,-2)), L::y(LD(-2,0)));
float4 f4 = h5.yzwx;
const float4 Ao = float4(1,-1,-1,1), Bo = float4(1,1,-1,-1), Co = float4(1.5,0.5,-0.5,0.5);
const float4 Ax = float4(1,-1,-1,1), Bx = float4(0.5,2,-0.5,-2), Cx = float4(1,1,-0.5,0);
const float4 Ay = float4(1,-1,-1,1), By = float4(2,0.5,-2,-0.5), Cy = float4(2,0,-1,0.5);
float aa = clamp(0.5 * (fw.x + fw.y), 0.02, 0.5);
float4 fx = smoothstep(Co - aa, Co + aa, Ao * f.y + Bo * f.x);
float4 fl = smoothstep(Cx - aa, Cx + aa, Ax * f.y + Bx * f.x);
float4 fu = smoothstep(Cy - aa, Cy + aa, Ay * f.y + By * f.x);
float4 n0 = step(0.001, abs(e - ff)) * step(0.001, abs(e - h));
#define EQ(a,b) (float4(L::eq(a,b)))
#define NE(a,b) (1.0 - float4(L::eq(a,b)))
float4 lv1 = n0 * saturate(NE(ff,b) * NE(ff,c) + NE(h,d) * NE(h,g) + EQ(e,i) * (NE(ff,f4) * NE(ff,i4) + NE(h,h5) * NE(h,i5)) + EQ(e,g) + EQ(e,c));
float4 edge = lv1 * step(L::wd(e,c,g,i,h5,f4,h,ff) + 0.001, L::wd(h,d,i5,ff,i4,b,e,i));
float4 eL = edge * step(2.0 * L::d(ff,g), L::d(h,c)) * step(0.001, abs(e - g)) * step(0.001, abs(d - g));
float4 eU = edge * step(2.0 * L::d(h,c), L::d(ff,g)) * step(0.001, abs(e - c)) * step(0.001, abs(b - c));
float4 k = max(edge * fx, max(eL * fl, eU * fu));
float4 px = step(L::d(e,ff), L::d(e,h));
// premultiplied, so see-through texels never leak their hidden color into an outline
#define PM(c) float4((c).rgb * (c).a, (c).a)
float4 q0 = lerp(PM(H), PM(F), px.x), q1 = lerp(PM(F), PM(B), px.y), q2 = lerp(PM(B), PM(D), px.z), q3 = lerp(PM(D), PM(H), px.w);
float4 r = PM(E);
float m = max(max(k.x, k.y), max(k.z, k.w));
float4 q = k.x >= m ? q0 : k.y >= m ? q1 : k.z >= m ? q2 : q3;
r = lerp(r, q, m);
return float4(r.rgb / max(r.a, 1e-4), r.a);
