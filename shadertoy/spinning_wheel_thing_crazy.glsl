
float sdSegment( in vec2 p, in vec2 a, in vec2 b )
{
    vec2 pa = p-a, ba = b-a;
    float h = clamp( dot(pa,ba)/dot(ba,ba), 0.0, 1.0 );
    return length( pa - ba*h );
}


void mainImage( out vec4 fragColor, in vec2 fragCoord )
{
    // Normalized pixel coordinates (from 0 to 1)
    //vec2 uv = fragCoord/iResolution.xy;
    vec2 uv = (fragCoord - iResolution.xy/2.) / iResolution.y * 2.;


    //int x = int(fragCoord.x + cos(iTime*2.)*sin(iTime)*100.);
    //int y = int(fragCoord.y + sin(iTime*2.)*100.);
    
    int x = int(fragCoord.x);
    int y = int(fragCoord.y);
    
    
    
    float xor = float(x ^ y);
    xor = mod(xor / 1000. + iTime/2., 1.);

    vec3 col;
    
    #define ncos(x) (cos(x)/2.+.5)
    #define nsin(x) (sin(x)/2.+.5)
    
    
    vec3 lowerHalf = vec3(xor, 0., xor);
    vec3 upperHalf = vec3(nsin(uv.x*5. + nsin(uv.x + uv.y * 4. + iTime)*2.));
    upperHalf = upperHalf.x < .7 ? upperHalf : vec3(upperHalf.x*2., upperHalf.x,0.);
    
    
    float ny = fragCoord.y / iResolution.y;
    float ny1 = pow(ny, .2);
    float ny2 = pow(ny, 1./.2);
    col = mix(lowerHalf, upperHalf, mix(1. - ny2, ny1, nsin(iTime) + fract(tan(iTime))*20. ) );
    
    #define PI 3.141592653589793
    #define TAU (PI*2.)
    float dist = distance(uv, vec2(cos(iTime), sin(iTime*2.))) - .5+sin(fract(iTime*2.)*TAU)/2.;
    
    
    float distToLines=99999999999999999.;
    
    #define SPOKES 12.
    for (float i = SPOKES; bool(i--);) {
        float ang = i/SPOKES * TAU;
        float line = sdSegment(uv, vec2(0.), vec2(cos(ang + iTime*2.), sin(ang+iTime*3.))* ((tan(cos(iTime*8.))/2.+.5) +.5)      )-.1;
        dist = min(dist, line);
        distToLines = min(distToLines, line);
    }
    
    if (dist < 0.) {
        vec3 vec = vec3(-dist*10., -dist*5., 0.)*1.2;
        
        col = vec3(ivec3(col * 100.) ^ ivec3(vec * 10.)) / 100.;
    } else {
        float glow = 1./dist/10.;
        
        float lineGlow = 1./distToLines/10.;
        
        col *= vec3(glow/2., glow, glow)/5. + vec3(lineGlow)/5.;
        
        
        float midLine = 1./abs(uv.y+sin(upperHalf.x*TAU*2.)*1.)/20.;
        midLine *= 1.-upperHalf.x;
        
        midLine = midLine < 0. ? 0. : midLine;
        col += vec3(midLine,midLine,midLine/3.);
    }
    
    // Output to screen
    fragColor = vec4(col,1.0);
}

