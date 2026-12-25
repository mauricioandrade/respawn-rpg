shader_type canvas_item;
// Parede escura com um feixe de luz por herói, mais forte no escolhido.

uniform float selected_x = 100.0;

varying vec2 place;

void vertex() {
	place = VERTEX;
}

void fragment() {
	vec2 pixel = floor(place);
	float light = 0.62;
	for (int i = 0; i < 3; i++) {
		float center = 100.0 + float(i) * 140.0;
		float edge = abs(pixel.x - center) - (30.0 + pixel.y * 0.16);
		bool checker = mod(pixel.x + pixel.y, 2.0) < 1.0;
		if (pixel.y < 140.0 && (edge < -3.0 || (edge < 3.0 && checker))) {
			light = abs(center - selected_x) < 1.0 ? 1.35 : 0.9;
		}
	}
	COLOR.rgb *= light;
}
