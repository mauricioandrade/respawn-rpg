shader_type sky;
// Céu de cada região: três cores, sol ou lua, nuvens em blocos e estrelas.
// As cores são lineares e podem passar de 1, para o brilho pegar.

uniform vec3 sun_position = vec3(-0.2, 0.085, -1.0);
uniform vec3 horizon_color = vec3(1.1, 0.5, 0.15);
uniform vec3 middle_color = vec3(0.86, 0.27, 0.21);
uniform vec3 top_color = vec3(0.32, 0.14, 0.36);
uniform float middle_height = 0.13;
uniform float top_height = 0.34;
uniform vec3 disc_color = vec3(4.0, 2.8, 1.3);
uniform float disc_size = 0.9992;
uniform vec3 halo_color = vec3(1.0, 0.42, 0.1);
uniform float halo = 1.0;
uniform vec3 cloud_light = vec3(1.0);
uniform vec3 cloud_dark = vec3(0.5);
uniform float clouds = 0.0;
uniform float stars = 0.0;
uniform float cloud_speed = 0.006;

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

float layers(vec2 p) {
	return noise(p) * 0.5 + noise(p * 2.1) * 0.27 + noise(p * 4.3) * 0.15 + noise(p * 8.7) * 0.08;
}

void sky() {
	float height = max(EYEDIR.y, 0.0);
	vec3 color = mix(horizon_color, middle_color, smoothstep(0.0, middle_height, height));
	color = mix(color, top_color, smoothstep(middle_height * 0.77, top_height, height));
	vec3 sun = normalize(sun_position);
	float near_sun = max(dot(EYEDIR, sun), 0.0);
	vec2 at = floor(vec2(EYEDIR.x / -EYEDIR.z, EYEDIR.y) * 420.0) / 420.0;
	float star = step(0.9975, hash(at * 420.0)) * smoothstep(0.02, 0.2, height);
	color += vec3(0.8, 0.9, 1.0) * star * stars;
	color += halo_color * pow(near_sun, 12.0) * 0.25 * halo;
	color += halo_color * pow(near_sun, 160.0) * 0.9 * halo;
	color = mix(color, disc_color, smoothstep(disc_size, disc_size + 0.0002, near_sun));
	vec2 p = vec2(at.x * 5.0 + TIME * cloud_speed, at.y * 26.0);
	float body = layers(p);
	float mass = smoothstep(1.0 - clouds, 1.0 - clouds + 0.16, body + 0.22);
	mass = floor(mass * 4.0 + 0.5) / 4.0;
	float lit = smoothstep(-0.06, 0.12, body - layers(p + vec2(0.0, 0.7)));
	vec3 cloud = mix(cloud_dark, cloud_light, floor(lit * 3.0 + 0.5) / 3.0);
	color = mix(color, cloud, mass * smoothstep(0.015, 0.07, height) * 0.85);
	COLOR = color;
}
