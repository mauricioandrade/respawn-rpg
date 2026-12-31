shader_type spatial;
render_mode unshaded, shadows_disabled, cull_disabled, fog_disabled, depth_draw_never;
// Neblina, penumbra ou facho: degradê de cima para baixo.

uniform vec4 top_color : source_color = vec4(1.0, 1.0, 1.0, 0.0);
uniform vec4 bottom_color : source_color = vec4(1.0);
// 0: de ponta a ponta. 1: some dos dois lados.
uniform float side_fade : hint_range(0.0, 1.0) = 0.0;

void fragment() {
	vec4 color = mix(top_color, bottom_color, UV.y);
	ALBEDO = color.rgb;
	ALPHA = color.a * mix(1.0, pow(max(sin(UV.x * PI), 0.0), 1.4), side_fade);
}
