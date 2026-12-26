shader_type sky;
// Vazio claro atrás do salão: dourado embaixo, lilás em cima, com fachos de luz.

void sky() {
	float height = clamp(EYEDIR.y * 2.5 + 0.1, 0.0, 1.0);
	vec3 color = mix(vec3(0.80, 0.50, 0.42), vec3(0.22, 0.15, 0.42), smoothstep(0.0, 0.7, height));
	float angle = atan(EYEDIR.x, EYEDIR.y + 0.12);
	float rays = 0.5 + 0.5 * sin(angle * 22.0 + sin(TIME * 0.15) * 0.8);
	COLOR = color + vec3(0.20, 0.16, 0.10) * rays * rays * (1.0 - height);
}
