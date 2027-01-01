shader_type spatial;
render_mode cull_disabled, specular_disabled;
// Folhas e tufos: cor por instância, quadro da folha em INSTANCE_CUSTOM.x e um balanço leve.

uniform sampler2D albedo : source_color, filter_nearest;
uniform float frames = 1.0;
uniform float sway = 0.035;
// Quanto se dobra quando o herói passa perto.
uniform float bend = 0.0;

global uniform vec3 hero_position;

void vertex() {
	// INSTANCE_CUSTOM.y espelha o desenho. Espelhar pela escala viraria a luz ao contrário.
	UV.x = (mix(UV.x, 1.0 - UV.x, INSTANCE_CUSTOM.y) + INSTANCE_CUSTOM.x) / frames;
	vec3 origin = MODEL_MATRIX[3].xyz;
	// Só a parte de cima balança.
	VERTEX.x += sin(TIME * 1.4 + origin.x * 0.7 + origin.z) * sway * (VERTEX.y + 0.5);
	vec2 away = origin.xz - hero_position.xz;
	float push = (1.0 - smoothstep(0.3, 1.5, length(away))) * bend * (VERTEX.y + 0.5);
	VERTEX.x += (away.x < 0.0 ? -push : push);
	VERTEX.y -= push * 0.4;
}

void fragment() {
	vec4 texel = texture(albedo, UV);
	ALBEDO = texel.rgb * COLOR.rgb;
	ALPHA = texel.a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;
	BACKLIGHT = vec3(0.12);
}
