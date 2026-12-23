#version 330
#extension GL_ARB_separate_shader_objects : require
#include <minecraft:globals.glsl>
#include <minecraft:dynamictransforms.glsl>
#include <minecraft:projection.glsl>
#include <minecraft:fog.glsl>

layout(location = 0) in vec3 Position;
layout(location = 1) in vec4 Color;
layout(location = 2) in vec3 Normal;
layout(location = 3) in float LineWidth;

layout(location = 0) out float sphericalVertexDistance;
layout(location = 1) out float cylindricalVertexDistance;
layout(location = 2) out vec4 vertexColor;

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
    // CameraOffset is floor(camera) - camera. Exclude adjacent blocks.
    return all(lessThan(abs(origin - CameraOffset), vec3(0.0001)));
}

vec4 projectLinePoint(vec3 position) {
    vec4 view = ModelViewMat * vec4(position, 1.0);
    view.xyz *= 255.0 / 256.0;
    return ProjMat * view;
}

void main() {
    int id = gl_VertexIndex;
    vertexColor = Color;
    sphericalVertexDistance = fog_spherical_distance(Position);
    cylindricalVertexDistance = fog_cylindrical_distance(Position);
    vec4 point = projectLinePoint(Position);
    bool hide = isEyeCellEdge(id);

    // Expand ordinary line segments to their requested width in screen pixels.
    vec4 next = projectLinePoint(Position + Normal);
    vec2 delta = (next.xy * point.w - point.xy * next.w) * ScreenSize;
    float magnitude = length(delta);
    if (magnitude > 0.0) {
        vec2 perpendicular = vec2(-delta.y, delta.x) / magnitude;
        if (perpendicular.x < 0.0) perpendicular = -perpendicular;
        float side = (id & 1) == 0 ? 1.0 : -1.0;
        point.xy += perpendicular * (side * LineWidth * point.w) / ScreenSize;
    }
    // Clip the complete edge, including vertices behind the near plane.
    gl_Position = hide ? vec4(2.0, 2.0, 2.0, 1.0) : point;
    vertexColor.a = hide ? 0.0 : Color.a;
}
