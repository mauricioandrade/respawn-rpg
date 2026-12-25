shader_type spatial;
render_mode cull_disabled, specular_disabled;
// Folhas e tufos: cor por instância, quadro da folha em INSTANCE_CUSTOM.x e um balanço leve.

uniform sampler2D albedo : source_color, filter_nearest;
uniform float frames = 1.0;
uniform float sway = 0.035;

void vertex() {
	UV.x = (UV.x + INSTANCE_CUSTOM.x) / frames;
	vec3 origin = MODEL_MATRIX[3].xyz;
	// Só a parte de cima balança.
	VERTEX.x += sin(TIME * 1.4 + origin.x * 0.7 + origin.z) * sway * (VERTEX.y + 0.5);
}

void fragment() {
	vec4 texel = texture(albedo, UV);
	ALBEDO = texel.rgb * COLOR.rgb;
	ALPHA = texel.a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;
	BACKLIGHT = vec3(0.12);
}
