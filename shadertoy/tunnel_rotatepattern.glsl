
#define PI 3.141592653589793238462643383279502884197169399375105
#define TAU (PI*2.)
#define w(x) abs(mod(x,2.)-1.)
#define lerp(a,b,t) (a + t * (b-a))


vec3 img(vec2 p) {

    float t = (iTime);
    //float rot = t/10.;
    
    float bound = 0.4;

    float l = clamp(w(iTime/2.)*2.-1., -bound, bound) * (1./bound) / 2. + .5;

    float rot = lerp(PI/2., PI/1., l);
    //rot=PI/4.;
    vec2 p2 = p;
    float at = atan(p2.y,p2.x);
    float le = length(p2);
    p2 = vec2(cos(at + rot) * le, sin(at + rot) * le);
    
    vec3 pattern = vec3(sin(p2.y*TAU*5.) + sin(p2.x*TAU*5.));

    return pattern;
}

void mainImage( out vec4 fragColor, in vec2 fragCoord )
{
    vec2 d = fragCoord - iResolution.xy/2.;
    vec2 uv = d/iResolution.y;

    float ang01 = atan(uv.y,uv.x)/PI/2.+.5;
    
    
    float D = length(uv);
    
    vec2 lol = vec2(ang01, .1/D);
    
    vec3 col = img(lol);
    
    
    col *= pow(D*1.1,3.);

    col = pow(col, vec3(1./2.2));

    // Output to screen
    fragColor = vec4(col,1.0);
}

