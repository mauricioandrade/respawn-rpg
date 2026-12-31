shader_type spatial;
render_mode unshaded, shadows_disabled;
// Lago em blocos de pixel, com o caminho de luz embaixo do sol.

uniform vec3 near_color : source_color = vec3(0.33, 0.38, 0.62);
uniform vec3 far_color : source_color = vec3(0.98, 0.62, 0.45);
// Reflexo do sol ou da lua na água.
uniform vec3 path_color = vec3(1.8, 0.95, 0.35);
uniform vec3 path_glow = vec3(0.5, 0.22, 0.08);
uniform vec3 sun_position = vec3(-0.2, 0.085, -1.0);

varying vec3 world;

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

void vertex() {
	world = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	vec3 to_pixel = world - CAMERA_POSITION_WORLD;
	float distance_to_eye = length(to_pixel);
	float blocks = mix(8.0, 2.0, smoothstep(20.0, 110.0, distance_to_eye));
	vec2 p = floor(world.xz * blocks) / blocks;
	float ripple = noise(p * vec2(0.5, 1.7) + TIME * vec2(0.35, 0.5)) * 0.6
		+ noise(p * vec2(1.1, 3.2) - TIME * vec2(0.4, 0.2)) * 0.4;
	vec3 color = mix(near_color, far_color, smoothstep(12.0, 95.0, -world.z));
	color *= mix(1.0, 1.5, smoothstep(0.5, 0.62, ripple));
	float aside = normalize(to_pixel.xz).x - normalize(sun_position.xz).x;
	float path = exp(-aside * aside * 170.0);
	color += path_color * path * smoothstep(0.46, 0.66, ripple + path * 0.09);
	color += path_glow * path * 0.5;
	ALBEDO = color;
}
