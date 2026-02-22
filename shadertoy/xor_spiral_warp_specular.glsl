
#define nsin(x) (sin(x)/2.+.5)
#define tri(x) abs(mod(x, 2.) - 1.)

vec2 uv;
float d;

float l(vec2 fc, vec2 mul, float n, float wr, float r) {
    float b = float( int(fc.x) ^ int(fc.y) )/900.;
    b = mod(b + iTime, 1.);

    
    uv += vec2(b*2.-1.)*mul/9.;
    float s = nsin( atan(uv.y, uv.x) * n +d*wr - iTime*r);

    return s;
}

void mainImage( out vec4 fragColor, in vec2 fragCoord )
{

    // Normalized pixel coordinates (from 0 to 1)
    uv = fragCoord.xy - iResolution.xy/2.;
    uv /= iResolution.y;
    d = length(uv);

 
    vec3 col;

    col = vec3(
        l(fragCoord, vec2(cos(iTime), sin(d)), 5., 5., 9.),
        l(fragCoord, vec2(.2,.2), 4., 5., 7.),
        l(fragCoord, vec2(-1.,1.), 5., -5., 4.)
     );
     
    // from https://www.shadertoy.com/view/ctfyD4
    float spec = normalize(
        vec3(
            length(dFdx(col)),
            length(dFdy(col)),
            
            // perhaps this should use a constant instead of iResolution.y
            .3 / iResolution.y
        )
    ).z;
    
    col *= pow(spec, 1.2);
    col *= 20.;

    col = pow(col, vec3(1./2.2));
    // Output to screen
    fragColor = vec4(col,1.0);
}

