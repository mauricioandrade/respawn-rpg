shader_type sky;
// Pôr do sol: laranja no horizonte, roxo no alto e o disco do sol perto da água.

uniform vec3 sun_position = vec3(-0.2, 0.085, -1.0);
uniform vec3 horizon_color = vec3(1.1, 0.5, 0.15);
uniform vec3 middle_color = vec3(0.86, 0.27, 0.21);
uniform vec3 top_color = vec3(0.32, 0.14, 0.36);

void sky() {
	float height = max(EYEDIR.y, 0.0);
	vec3 color = mix(horizon_color, middle_color, smoothstep(0.0, 0.13, height));
	color = mix(color, top_color, smoothstep(0.1, 0.34, height));
	float near_sun = max(dot(EYEDIR, normalize(sun_position)), 0.0);
	color += vec3(1.0, 0.42, 0.1) * pow(near_sun, 10.0) * 0.2;
	color += vec3(1.4, 0.75, 0.2) * pow(near_sun, 90.0) * 0.6;
	color += vec3(4.0, 2.8, 1.3) * smoothstep(0.9990, 0.9994, near_sun);
	COLOR = color;
}
