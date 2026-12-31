shader_type spatial;
render_mode unshaded, shadows_disabled, cull_disabled, fog_disabled, depth_draw_never;
// Coluna de fumaça ao longe: nasce fina, engorda e entorta com o vento.

uniform vec4 color : source_color = vec4(0.09, 0.06, 0.06, 0.75);
uniform float seed = 0.0;

float hash(vec2 p) {
	return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
}

float noise(vec2 p) {
	vec2 cell = floor(p);
	vec2 f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(
		mix(hash(cell), hash(cell + vec2(1.0, 0.0)), f.x),
		mix(hash(cell + vec2(0.0, 1.0)), hash(cell + vec2(1.0, 1.0)), f.x),
		f.y);
}

void fragment() {
	float height = 1.0 - UV.y;
	float rise = height * 7.0 - TIME * 0.16 + seed;
	float middle = 0.15 + 0.5 * height * height + (noise(vec2(seed, rise * 0.7)) - 0.5) * 0.16 * height;
	float width = 0.035 + 0.17 * height;
	float aside = abs(UV.x - middle) / width + (noise(vec2(UV.x * 14.0 + seed, rise * 2.0)) - 0.5) * 0.7;
	ALBEDO = color.rgb;
	ALPHA = color.a * smoothstep(1.0, 0.2, aside) * pow(max(1.0 - height, 0.0), 0.7) * smoothstep(0.0, 0.04, UV.x);
}
