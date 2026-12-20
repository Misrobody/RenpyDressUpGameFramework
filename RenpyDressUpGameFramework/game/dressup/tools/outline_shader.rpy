define config.gl2 = True

init python:
    renpy.register_shader("remix.smoothstep_outline",
        variables="""
uniform vec2 u_model_size;
uniform float u_lod_bias;
uniform sampler2D tex0;
varying vec2 v_tex_coord;

uniform float u_threshold;
uniform float u_width;
uniform float u_step_start;
uniform float u_step_end;
uniform vec4 u_color;
uniform vec4 u_far_color;
uniform vec4 u_low_color;
uniform float u_low_color_fade;
uniform float u_mesh_pad;
        """,
        vertex_300="""
        """,
        fragment_functions="""
float get_step_alpha(float d, float s, float e)
{
    return smoothstep(s, s + 1.0 - e, d) * (1.0 - smoothstep(e, 1.0, d));
}

bool find_opaque(float x, float y, vec2 pos, vec2 pxo, float lod, sampler2D tex0, float threshold) {
    if (texture2D(tex0, clamp(pos + pxo, 0.0, 1.0), lod).a >= threshold) return true;
    if (x > 0.1 && texture2D(tex0, clamp(pos + vec2(-pxo.x, pxo.y), 0.0, 1.0), lod).a >= threshold) return true;
    if (y > 0.1) {
        if (texture2D(tex0, clamp(pos + vec2(pxo.x, -pxo.y), 0.0, 1.0), lod).a >= threshold) return true;
        if (x > 0.1 && texture2D(tex0, clamp(pos - pxo, 0.0, 1.0), lod).a >= threshold) return true;
    }
    return false;
}

float opaque_distance(vec2 pos, float lod, sampler2D tex0, float threshold, 
                    float u_width, vec2 pixel_size, float max_dist) {
    float nearest = 0.0;
    for (float x = 1.0; x <= u_width; x += 1.0) {
        float x_dist = pow(x, 2);
        for (float y = 0.0; y <= x; y += 1.0) {
            float d = pow(y, 2) + x_dist;
            if (nearest > 0.1) max_dist = nearest;
            if (d > max_dist) break;

            vec2 pxo = vec2(x, y) * pixel_size;
            if (find_opaque(x, y, pos, pxo, lod, tex0, threshold)) nearest = d;

            if (x > y) {
                vec2 pyo = vec2(y, x) * pixel_size;
                if (find_opaque(y, x, pos, pyo, lod, tex0, threshold)) nearest = d;
            }
        }
    }
    return nearest;
}
        """,
        fragment_300="""
vec2 padded_size = u_model_size;
if (u_mesh_pad > 0.5) padded_size += vec2(u_width) * 2.0;

vec2 pos = v_tex_coord.xy;
vec2 pixel_size = vec2(1.0) / padded_size;
float max_dist = pow(u_width, 2.0);

vec4 base = texture2D(tex0, pos, u_lod_bias);

// Only draw outline in transparent regions
if (base.a < u_threshold) {
    float near = opaque_distance(pos, u_lod_bias, tex0, u_threshold, u_width, pixel_size, max_dist);
    if (near > 0.1) {
        float dist = sqrt(near) / u_width;
        float color_dist = (dist - u_step_start) / (u_step_end - u_step_start);
        vec4 color = mix(u_color, u_far_color, color_dist);
        float alpha = get_step_alpha(dist, u_step_start, u_step_end);

        if (u_low_color != u_color && alpha < 0.99) {
            color = (u_low_color_fade > 0.5) ? 
                mix(u_low_color, color, clamp(alpha * alpha, 0.0, 1.0)) : 
                u_low_color;
        }

        alpha *= u_color.a;
        gl_FragColor = vec4(color.rgb, alpha);
    } else {
        discard; // fully transparent
    }
} else {
    gl_FragColor = base;
}

        """)

transform outline(
        width=10.0, 
        threshold=0.95, 
        color=None, 
        far_color=None,
        low_color="#00000000",
        low_color_fade=True,
        step_start=-0.25, 
        step_end=0.75,
        mesh_pad=True):
    mesh True
    mesh_pad (False if not mesh_pad else (int(width),) * 4)
    shader "remix.smoothstep_outline"
    u_width float(width)
    u_threshold float(threshold)
    u_step_start float(step_start)
    u_step_end min(1.0, max(0.0, float(step_end)))
    u_color Color(color).rgba
    u_far_color (Color(far_color).rgba if far_color else Color(color).rgba)
    u_low_color (Color(low_color).rgba if low_color else Color(color).rgba)
    u_low_color_fade (1.0 if low_color_fade else 0.0)
    u_mesh_pad (1.0 if mesh_pad else 0.0)

transform animated_outline():
    outline(
        width=15.0, 
        color="#FFF",
        step_start=0.4, 
        step_end=0.8)
    linear 1.5 u_width 0.0 u_step_start -0.2
    linear 1.5 u_width 15.0 u_step_start 0.4
    repeat
