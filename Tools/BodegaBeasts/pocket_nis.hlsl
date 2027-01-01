// NVIDIA Image Scaling SDK (NVScaler), ported for this game.
// The MIT License(MIT)
// 
// Copyright(c) 2022 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
// 
// Permission is hereby granted, free of charge, to any person obtaining a copy of
// this software and associated documentation files(the "Software"), to deal in
// the Software without restriction, including without limitation the rights to
// use, copy, modify, merge, publish, distribute, sublicense, and / or sell copies of
// the Software, and to permit persons to whom the Software is furnished to do so,
// subject to the following conditions :
// 
// The above copyright notice and this permission notice shall be included in all
// copies or substantial portions of the Software.
// 
// THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
// IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS
// FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.IN NO EVENT SHALL THE AUTHORS OR
// COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER
// IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN
// CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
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
struct Z {
static float CS(int a, int b) { const float t[384] = { 0, 0, 1, 0, 0, 0, 0.0029, -0.0127, 1, 0.0132, -0.0034, 0, 0.0063, -0.0249, 0.9985, 0.0269, -0.0068, 0, 0.0088, -0.0361, 0.9956, 0.0415, -0.0103, 0.0005, 0.0117, -0.0474, 0.9932, 0.0562, -0.0142, 0.0005, 0.0142, -0.0576, 0.9897, 0.0713, -0.0181, 0.0005, 0.0166, -0.0674, 0.9844, 0.0874, -0.022, 0.001, 0.0186, -0.0762, 0.9785, 0.104, -0.0264, 0.0015, 0.0205, -0.085, 0.9727, 0.1206, -0.0308, 0.002, 0.0225, -0.0928, 0.9648, 0.1382, -0.0352, 0.0024, 0.0239, -0.1006, 0.9575, 0.1558, -0.0396, 0.0029, 0.0254, -0.1074, 0.9487, 0.1738, -0.0439, 0.0034, 0.0264, -0.1138, 0.939, 0.1929, -0.0488, 0.0044, 0.0278, -0.1191, 0.9282, 0.2119, -0.0537, 0.0049, 0.0288, -0.1245, 0.917, 0.231, -0.0581, 0.0059, 0.0293, -0.1294, 0.9058, 0.251, -0.063, 0.0063, 0.0303, -0.1333, 0.8926, 0.271, -0.0679, 0.0073, 0.0308, -0.1367, 0.8789, 0.2915, -0.0728, 0.0083, 0.0308, -0.1401, 0.8657, 0.312, -0.0776, 0.0093, 0.0313, -0.1426, 0.8506, 0.333, -0.0825, 0.0103, 0.0313, -0.1445, 0.8354, 0.354, -0.0874, 0.0112, 0.0313, -0.146, 0.8193, 0.3755, -0.0923, 0.0122, 0.0313, -0.147, 0.8022, 0.3965, -0.0967, 0.0137, 0.0308, -0.1479, 0.7856, 0.4185, -0.1016, 0.0146, 0.0303, -0.1479, 0.7681, 0.4399, -0.106, 0.0156, 0.0298, -0.1479, 0.7505, 0.4614, -0.1104, 0.0166, 0.0293, -0.147, 0.7314, 0.4829, -0.1147, 0.0181, 0.0288, -0.146, 0.7119, 0.5049, -0.1187, 0.019, 0.0278, -0.1445, 0.6929, 0.5264, -0.1226, 0.02, 0.0273, -0.1431, 0.6724, 0.5479, -0.126, 0.0215, 0.0264, -0.1411, 0.6528, 0.5693, -0.1299, 0.0225, 0.0254, -0.1387, 0.6323, 0.5903, -0.1328, 0.0234, 0.0244, -0.1357, 0.6113, 0.6113, -0.1357, 0.0244, 0.0234, -0.1328, 0.5903, 0.6323, -0.1387, 0.0254, 0.0225, -0.1299, 0.5693, 0.6528, -0.1411, 0.0264, 0.0215, -0.126, 0.5479, 0.6724, -0.1431, 0.0273, 0.02, -0.1226, 0.5264, 0.6929, -0.1445, 0.0278, 0.019, -0.1187, 0.5049, 0.7119, -0.146, 0.0288, 0.0181, -0.1147, 0.4829, 0.7314, -0.147, 0.0293, 0.0166, -0.1104, 0.4614, 0.7505, -0.1479, 0.0298, 0.0156, -0.106, 0.4399, 0.7681, -0.1479, 0.0303, 0.0146, -0.1016, 0.4185, 0.7856, -0.1479, 0.0308, 0.0137, -0.0967, 0.3965, 0.8022, -0.147, 0.0313, 0.0122, -0.0923, 0.3755, 0.8193, -0.146, 0.0313, 0.0112, -0.0874, 0.354, 0.8354, -0.1445, 0.0313, 0.0103, -0.0825, 0.333, 0.8506, -0.1426, 0.0313, 0.0093, -0.0776, 0.312, 0.8657, -0.1401, 0.0308, 0.0083, -0.0728, 0.2915, 0.8789, -0.1367, 0.0308, 0.0073, -0.0679, 0.271, 0.8926, -0.1333, 0.0303, 0.0063, -0.063, 0.251, 0.9058, -0.1294, 0.0293, 0.0059, -0.0581, 0.231, 0.917, -0.1245, 0.0288, 0.0049, -0.0537, 0.2119, 0.9282, -0.1191, 0.0278, 0.0044, -0.0488, 0.1929, 0.939, -0.1138, 0.0264, 0.0034, -0.0439, 0.1738, 0.9487, -0.1074, 0.0254, 0.0029, -0.0396, 0.1558, 0.9575, -0.1006, 0.0239, 0.0024, -0.0352, 0.1382, 0.9648, -0.0928, 0.0225, 0.002, -0.0308, 0.1206, 0.9727, -0.085, 0.0205, 0.0015, -0.0264, 0.104, 0.9785, -0.0762, 0.0186, 0.001, -0.022, 0.0874, 0.9844, -0.0674, 0.0166, 0.0005, -0.0181, 0.0713, 0.9897, -0.0576, 0.0142, 0.0005, -0.0142, 0.0562, 0.9932, -0.0474, 0.0117, 0.0005, -0.0103, 0.0415, 0.9956, -0.0361, 0.0088, 0, -0.0068, 0.0269, 0.9985, -0.0249, 0.0063, 0, -0.0034, 0.0132, 1, -0.0127, 0.0029 }; return t[clamp(a, 0, 63) * 6 + b]; }
static float CU(int a, int b) { const float t[384] = { 0, -0.6001, 1.2002, -0.6001, 0, 0, 0.0029, -0.6084, 1.1987, -0.5903, -0.0029, 0, 0.0049, -0.6147, 1.1958, -0.5791, -0.0068, 0.0005, 0.0073, -0.6196, 1.189, -0.5659, -0.0103, 0, 0.0093, -0.6235, 1.1802, -0.5513, -0.0151, 0, 0.0112, -0.6265, 1.1699, -0.5352, -0.0195, 0.0005, 0.0122, -0.627, 1.1582, -0.5181, -0.0259, 0.0005, 0.0142, -0.6284, 1.1455, -0.5005, -0.0317, 0.0005, 0.0156, -0.6265, 1.1274, -0.479, -0.0386, 0.0005, 0.0166, -0.6235, 1.1089, -0.457, -0.0454, 0.001, 0.0176, -0.6187, 1.0879, -0.4346, -0.0532, 0.001, 0.0181, -0.6138, 1.0659, -0.4102, -0.0615, 0.0015, 0.019, -0.6069, 1.0405, -0.3843, -0.0698, 0.0015, 0.0195, -0.6006, 1.0161, -0.3574, -0.0796, 0.002, 0.02, -0.5928, 0.9893, -0.3286, -0.0898, 0.0024, 0.02, -0.582, 0.958, -0.2988, -0.1001, 0.0029, 0.02, -0.5728, 0.9292, -0.269, -0.1104, 0.0034, 0.02, -0.562, 0.8975, -0.2368, -0.1226, 0.0039, 0.0205, -0.5498, 0.8643, -0.2046, -0.1343, 0.0044, 0.02, -0.5371, 0.8301, -0.1709, -0.1465, 0.0049, 0.0195, -0.5239, 0.7944, -0.1367, -0.1587, 0.0054, 0.0195, -0.5107, 0.7598, -0.1021, -0.1724, 0.0059, 0.019, -0.4966, 0.7231, -0.0649, -0.1865, 0.0063, 0.0186, -0.4819, 0.6846, -0.0288, -0.1997, 0.0068, 0.0186, -0.4668, 0.646, 0.0093, -0.2144, 0.0073, 0.0176, -0.4507, 0.6055, 0.0479, -0.229, 0.0083, 0.0171, -0.437, 0.5693, 0.0859, -0.2446, 0.0088, 0.0161, -0.4199, 0.5283, 0.1255, -0.2598, 0.0098, 0.0161, -0.4048, 0.4883, 0.1655, -0.2754, 0.0103, 0.0151, -0.3887, 0.4497, 0.2041, -0.291, 0.0107, 0.0142, -0.3711, 0.4072, 0.2446, -0.3066, 0.0117, 0.0137, -0.3555, 0.3672, 0.2852, -0.3228, 0.0122, 0.0132, -0.3394, 0.3262, 0.3262, -0.3394, 0.0132, 0.0122, -0.3228, 0.2852, 0.3672, -0.3555, 0.0137, 0.0117, -0.3066, 0.2446, 0.4072, -0.3711, 0.0142, 0.0107, -0.291, 0.2041, 0.4497, -0.3887, 0.0151, 0.0103, -0.2754, 0.1655, 0.4883, -0.4048, 0.0161, 0.0098, -0.2598, 0.1255, 0.5283, -0.4199, 0.0161, 0.0088, -0.2446, 0.0859, 0.5693, -0.437, 0.0171, 0.0083, -0.229, 0.0479, 0.6055, -0.4507, 0.0176, 0.0073, -0.2144, 0.0093, 0.646, -0.4668, 0.0186, 0.0068, -0.1997, -0.0288, 0.6846, -0.4819, 0.0186, 0.0063, -0.1865, -0.0649, 0.7231, -0.4966, 0.019, 0.0059, -0.1724, -0.1021, 0.7598, -0.5107, 0.0195, 0.0054, -0.1587, -0.1367, 0.7944, -0.5239, 0.0195, 0.0049, -0.1465, -0.1709, 0.8301, -0.5371, 0.02, 0.0044, -0.1343, -0.2046, 0.8643, -0.5498, 0.0205, 0.0039, -0.1226, -0.2368, 0.8975, -0.562, 0.02, 0.0034, -0.1104, -0.269, 0.9292, -0.5728, 0.02, 0.0029, -0.1001, -0.2988, 0.958, -0.582, 0.02, 0.0024, -0.0898, -0.3286, 0.9893, -0.5928, 0.02, 0.002, -0.0796, -0.3574, 1.0161, -0.6006, 0.0195, 0.0015, -0.0698, -0.3843, 1.0405, -0.6069, 0.019, 0.0015, -0.0615, -0.4102, 1.0659, -0.6138, 0.0181, 0.001, -0.0532, -0.4346, 1.0879, -0.6187, 0.0176, 0.001, -0.0454, -0.457, 1.1089, -0.6235, 0.0166, 0.0005, -0.0386, -0.479, 1.1274, -0.6265, 0.0156, 0.0005, -0.0317, -0.5005, 1.1455, -0.6284, 0.0142, 0.0005, -0.0259, -0.5181, 1.1582, -0.627, 0.0122, 0.0005, -0.0195, -0.5352, 1.1699, -0.6265, 0.0112, 0, -0.0151, -0.5513, 1.1802, -0.6235, 0.0093, 0, -0.0103, -0.5659, 1.189, -0.6196, 0.0073, 0.0005, -0.0068, -0.5791, 1.1958, -0.6147, 0.0049, 0, -0.0029, -0.5903, 1.1987, -0.6084, 0.0029 }; return t[clamp(a, 0, 63) * 6 + b]; }
static float4 GetEdgeMap(float p[4][4], int i, int j)
{
    const float g_0 = abs(p[0 + i][0 + j] + p[0 + i][1 + j] + p[0 + i][2 + j] - p[2 + i][0 + j] - p[2 + i][1 + j] - p[2 + i][2 + j]);
    const float g_45 = abs(p[1 + i][0 + j] + p[0 + i][0 + j] + p[0 + i][1 + j] - p[2 + i][1 + j] - p[2 + i][2 + j] - p[1 + i][2 + j]);
    const float g_90 = abs(p[0 + i][0 + j] + p[1 + i][0 + j] + p[2 + i][0 + j] - p[0 + i][2 + j] - p[1 + i][2 + j] - p[2 + i][2 + j]);
    const float g_135 = abs(p[1 + i][0 + j] + p[2 + i][0 + j] + p[2 + i][1 + j] - p[0 + i][1 + j] - p[0 + i][2 + j] - p[1 + i][2 + j]);

    const float g_0_90_max = max(g_0, g_90);
    const float g_0_90_min = min(g_0, g_90);
    const float g_45_135_max = max(g_45, g_135);
    const float g_45_135_min = min(g_45, g_135);

    float e_0_90 = 0;
    float e_45_135 = 0;

    if (g_0_90_max + g_45_135_max == 0)
    {
        return float4(0, 0, 0, 0);
    }

    e_0_90 = min(g_0_90_max / (g_0_90_max + g_45_135_max), 1.0f);
    e_45_135 = 1.0f - e_0_90;

    bool c_0_90 = (g_0_90_max > (g_0_90_min * (2.2011719))) && (g_0_90_max > (0.0625000)) && (g_0_90_max > g_45_135_min);
    bool c_45_135 = (g_45_135_max > (g_45_135_min * (2.2011719))) && (g_45_135_max > (0.0625000)) && (g_45_135_max > g_0_90_min);
    bool c_g_0_90 = g_0_90_max == g_0;
    bool c_g_45_135 = g_45_135_max == g_45;

    float f_e_0_90 = (c_0_90 && c_45_135) ? e_0_90 : 1.0f;
    float f_e_45_135 = (c_0_90 && c_45_135) ? e_45_135 : 1.0f;

    float weight_0 = (c_0_90 && c_g_0_90) ? f_e_0_90 : 0.0f;
    float weight_90 = (c_0_90 && !c_g_0_90) ? f_e_0_90 : 0.0f;
    float weight_45 = (c_45_135 && c_g_45_135) ? f_e_45_135 : 0.0f;
    float weight_135 = (c_45_135 && !c_g_45_135) ? f_e_45_135 : 0.0f;

    return float4(weight_0, weight_90, weight_45, weight_135);
}
static float CalcLTI(float p0, float p1, float p2, float p3, float p4, float p5, int phase_index)
{
    const bool selector = (phase_index <= 64 / 2);
    float sel = selector ? p0 : p3;
    const float a_min = min(min(p1, p2), sel);
    const float a_max = max(max(p1, p2), sel);
    sel = selector ? p2 : p5;
    const float b_min = min(min(p3, p4), sel);
    const float b_max = max(max(p3, p4), sel);

    const float a_cont = a_max - a_min;
    const float b_cont = b_max - b_min;

    const float cont_ratio = max(a_cont, b_cont) / (min(a_cont, b_cont) + (0.0039216));
    return (1.0f - saturate((cont_ratio - (2.0000000)) * (0.1250000))) * (1.0000000);
}
static float4 GetInterpEdgeMap(const float4 edge[2][2], float phase_frac_x, float phase_frac_y)
{
    float4 h0 = lerp(edge[0][0], edge[0][1], phase_frac_x);
    float4 h1 = lerp(edge[1][0], edge[1][1], phase_frac_x);
    return lerp(h0, h1, phase_frac_y);
}
static float EvalPoly6(const float pxl[6], int phase_int)
{
    float y = 0.f;
    {
        
        for (int i = 0; i < 6; ++i)
        {
            y += CS(phase_int,i) * pxl[i];
        }
    }
    float y_usm = 0.f;
    {
        
        for (int i = 0; i < 6; ++i)
        {
            y_usm += CU(phase_int,i) * pxl[i];
        }
    }

    // let's compute a piece-wise ramp based on luma
    const float y_scale = 1.0f - saturate((y * (1.0f / 1.0) - (0.4500000)) * (2.2222222));

    // scale the ramp to sharpen as a function of luma
    const float y_sharpness = y_scale * (1.2000000) + (0.4000000);

    y_usm *= y_sharpness;

    // scale the ramp to limit USM as a function of luma
    const float y_sharpness_limit = (y_scale * (0.3600000) + (0.1400000)) * y;

    y_usm = min(y_sharpness_limit, max(-y_sharpness_limit, y_usm));
    // reduce ringing
    y_usm *= CalcLTI(pxl[0], pxl[1], pxl[2], pxl[3], pxl[4], pxl[5], phase_int);

    return y + y_usm;
}
static float FilterNormal(const float p[6][6], int phase_x_frac_int, int phase_y_frac_int)
{
    float h_acc = 0.0f;
    
    for (int j = 0; j < 6; ++j)
    {
        float v_acc = 0.0f;
        
        for (int i = 0; i < 6; ++i)
        {
            v_acc += p[i][j] * CS(phase_y_frac_int,i);
        }
        h_acc += v_acc * CS(phase_x_frac_int,j);
    }

    // let's return the sum unpacked -> we can accumulate it later
    return h_acc;
}
static float AddDirFilters(float p[6][6], float phase_x_frac, float phase_y_frac, int phase_x_frac_int, int phase_y_frac_int, float4 w)
{
    float f = 0;
    if (w.x > 0.0f)
    {
        // 0 deg filter
        float interp0Deg[6];
        {
            
                for (int i = 0; i < 6; ++i)
                {
                    interp0Deg[i] = lerp(p[i][2], p[i][3], phase_x_frac);
                }
        }
        f += EvalPoly6(interp0Deg, phase_y_frac_int) * w.x;
    }
    if (w.y > 0.0f)
    {
        // 90 deg filter
        float interp90Deg[6];
        {
            
                for (int i = 0; i < 6; ++i)
                {
                    interp90Deg[i] = lerp(p[2][i], p[3][i], phase_y_frac);
                }
        }

        f += EvalPoly6(interp90Deg, phase_x_frac_int) * w.y;
    }
    if (w.z > 0.0f)
    {
        //45 deg filter
        float pphase_b45 = 0.5f + 0.5f * (phase_x_frac - phase_y_frac);

        float temp_interp45Deg[7];
        temp_interp45Deg[1] = lerp(p[2][1], p[1][2], pphase_b45);
        temp_interp45Deg[3] = lerp(p[3][2], p[2][3], pphase_b45);
        temp_interp45Deg[5] = lerp(p[4][3], p[3][4], pphase_b45);
        {
            pphase_b45 = pphase_b45 - 0.5f;
            float a = (pphase_b45 >= 0.f) ? p[0][2] : p[2][0];
            float b = (pphase_b45 >= 0.f) ? p[1][3] : p[3][1];
            float c = (pphase_b45 >= 0.f) ? p[2][4] : p[4][2];
            float d = (pphase_b45 >= 0.f) ? p[3][5] : p[5][3];
            temp_interp45Deg[0] = lerp(p[1][1], a, abs(pphase_b45));
            temp_interp45Deg[2] = lerp(p[2][2], b, abs(pphase_b45));
            temp_interp45Deg[4] = lerp(p[3][3], c, abs(pphase_b45));
            temp_interp45Deg[6] = lerp(p[4][4], d, abs(pphase_b45));
        }

        float interp45Deg[6];
        float pphase_p45 = phase_x_frac + phase_y_frac;
        if (pphase_p45 >= 1)
        {
            
                for (int i = 0; i < 6; i++)
                {
                    interp45Deg[i] = temp_interp45Deg[i + 1];
                }
            pphase_p45 = pphase_p45 - 1;
        }
        else
        {
            
                for (int i = 0; i < 6; i++)
                {
                    interp45Deg[i] = temp_interp45Deg[i];
                }
        }

        f += EvalPoly6(interp45Deg, int(pphase_p45 * 64)) * w.z;
    }
    if (w.w > 0.0f)
    {
        //135 deg filter
        float pphase_b135 = 0.5f * (phase_x_frac + phase_y_frac);

        float temp_interp135Deg[7];
        temp_interp135Deg[1] = lerp(p[3][1], p[4][2], pphase_b135);
        temp_interp135Deg[3] = lerp(p[2][2], p[3][3], pphase_b135);
        temp_interp135Deg[5] = lerp(p[1][3], p[2][4], pphase_b135);
        {
            pphase_b135 = pphase_b135 - 0.5f;
            float a = (pphase_b135 >= 0.f) ? p[5][2] : p[3][0];
            float b = (pphase_b135 >= 0.f) ? p[4][3] : p[2][1];
            float c = (pphase_b135 >= 0.f) ? p[3][4] : p[1][2];
            float d = (pphase_b135 >= 0.f) ? p[2][5] : p[0][3];
            temp_interp135Deg[0] = lerp(p[4][1], a, abs(pphase_b135));
            temp_interp135Deg[2] = lerp(p[3][2], b, abs(pphase_b135));
            temp_interp135Deg[4] = lerp(p[2][3], c, abs(pphase_b135));
            temp_interp135Deg[6] = lerp(p[1][4], d, abs(pphase_b135));
        }

        float interp135Deg[6];
        float pphase_p135 = 1 + (phase_x_frac - phase_y_frac);
        if (pphase_p135 >= 1)
        {
            
                for (int i = 0; i < 6; ++i)
                {
                    interp135Deg[i] = temp_interp135Deg[i + 1];
                }
            pphase_p135 = pphase_p135 - 1;
        }
        else
        {
            
                for (int i = 0; i < 6; ++i)
                {
                    interp135Deg[i] = temp_interp135Deg[i];
                }
        }

        f += EvalPoly6(interp135Deg, int(pphase_p135 * 64)) * w.w;
    }
    return f;
}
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
