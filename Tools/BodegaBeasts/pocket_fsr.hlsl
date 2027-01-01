// AMD FidelityFX Super Resolution 1.0 (EASU), ported for this game.
// Copyright (c) 2021 Advanced Micro Devices, Inc. All rights reserved.
// 
// Permission is hereby granted, free of charge, to any person obtaining a copy
// of this software and associated documentation files (the "Software"), to deal
// in the Software without restriction, including without limitation the rights
// to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
// copies of the Software, and to permit persons to whom the Software is
// furnished to do so, subject to the following conditions:
// 
// The above copyright notice and this permission notice shall be included in
// all copies or substantial portions of the Software.
// 
// THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
// IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
// FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.  IN NO EVENT SHALL THE
// AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
// LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
// OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
// THE SOFTWARE.
uint w_, h_; Tex.GetDimensions(w_, h_);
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
// both work on screen-like (not linear) colors; premultiplied so hidden colors never leak into outlines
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
Z::addTap(aC, aW, float2(0,-1) - pp, dir, len2, lob, clp, b);
Z::addTap(aC, aW, float2(1,-1) - pp, dir, len2, lob, clp, c);
Z::addTap(aC, aW, float2(-1,1) - pp, dir, len2, lob, clp, i);
Z::addTap(aC, aW, float2(0,1) - pp, dir, len2, lob, clp, j);
Z::addTap(aC, aW, float2(0,0) - pp, dir, len2, lob, clp, f);
Z::addTap(aC, aW, float2(-1,0) - pp, dir, len2, lob, clp, e);
Z::addTap(aC, aW, float2(1,1) - pp, dir, len2, lob, clp, k);
Z::addTap(aC, aW, float2(2,1) - pp, dir, len2, lob, clp, l);
Z::addTap(aC, aW, float2(2,0) - pp, dir, len2, lob, clp, h);
Z::addTap(aC, aW, float2(1,0) - pp, dir, len2, lob, clp, g);
Z::addTap(aC, aW, float2(1,2) - pp, dir, len2, lob, clp, q);
Z::addTap(aC, aW, float2(0,2) - pp, dir, len2, lob, clp, n);
float4 r = clamp(aC / aW, lo, hi); float3 col = saturate(r.rgb / max(r.a, 1e-4));
return float4(col * col, saturate(r.a));
