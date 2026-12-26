shader_type sky;
// Noite na cidade: azul-escuro, clarão alaranjado no horizonte e poucas estrelas.

float hash(vec2 p) {
	return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
}

void sky() {
	float height = clamp(EYEDIR.y, 0.0, 1.0);
	vec3 color = mix(vec3(0.085, 0.045, 0.085), vec3(0.018, 0.024, 0.075), smoothstep(0.0, 0.14, height));
	color = mix(color, vec3(0.005, 0.007, 0.03), smoothstep(0.1, 0.6, height));
	vec2 place = floor(vec2(EYEDIR.x / -EYEDIR.z, EYEDIR.y / -EYEDIR.z) * 260.0);
	float star = step(0.9965, hash(place)) * smoothstep(0.03, 0.15, height);
	COLOR = color + vec3(0.7, 0.78, 1.0) * star * hash(place + 3.0);
}
