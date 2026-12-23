#version 150
#moj_import <minecraft:fog.glsl>

in vec3 Position;
in vec3 Normal;
in vec4 Color;

uniform mat4 ModelViewMat;
uniform mat4 ProjMat;
uniform int FogShape;
uniform vec2 ScreenSize;
uniform float LineWidth;

out vec4 vertexColor;
out float vertexDistance;

// Mouse Input Light. Only match the default outline (black, alpha 102/255).
// A unit cube has four parallel edges per axis. Each endpoint is emitted
// twice for line expansion. Recover its local corner, then the cube origin.
// No block ID is available in this pass.
bool isEyeCellEdge(int id) {
    if (any(greaterThan(Color.rgb, vec3(0.001))) || abs(Color.a - 0.4) > 0.001)
        return false;

    vec3 corner = vec3((id >> 3) & 1, (id >> 2) & 1, (id >> 1) & 1);
    if (Normal.x > 0.999)      corner = corner.zxy;
    else if (Normal.y > 0.999) corner = corner.yzx;
    else if (Normal.z < 0.999) return false;

    vec3 origin = Position - corner;
    // 1.21.4 has no camera offset uniform. The eye is the origin of view space.
    return all(lessThanEqual(origin, vec3(0.0))) && all(greaterThan(origin, vec3(-1.0)));
}

vec4 projectLinePoint(vec3 position) {
    vec4 view = ModelViewMat * vec4(position, 1.0);
    view.xyz *= 255.0 / 256.0;
    return ProjMat * view;
}

void main() {
    int id = gl_VertexID;
    vertexColor = Color;
    vertexDistance = fog_distance(Position, FogShape);
    vec4 point = projectLinePoint(Position);
    gl_Position = point;

    // Leave the duplicate vertices coincident. No area, no color or depth writes.
    if (isEyeCellEdge(id)) return;

    // Expand ordinary line segments to their requested width in screen pixels.
    vec4 next = projectLinePoint(Position + Normal);
    vec2 delta = (next.xy * point.w - point.xy * next.w) * ScreenSize;
    float magnitude = length(delta);
    if (magnitude > 0.0) {
        vec2 perpendicular = vec2(-delta.y, delta.x) / magnitude;
        if (perpendicular.x < 0.0) perpendicular = -perpendicular;
        float side = (id & 1) == 0 ? 1.0 : -1.0;
        gl_Position.xy += perpendicular * (side * LineWidth * point.w) / ScreenSize;
    }
}
