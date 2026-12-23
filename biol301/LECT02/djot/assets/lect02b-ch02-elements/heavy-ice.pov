// Original BIOL 301 illustration. One glass contains ordinary water and two ice cubes.
#version 3.7;
#include "shapes.inc"

global_settings {
  assumed_gamma 1.0
  max_trace_level 12
  adc_bailout 0.008
  ambient_light rgb 1
}

#declare GlassBottom = 0.32;
#declare WaterLevel = 3.50;
#declare CubeSide = 1.18;
#declare CubeRadius = 0.145;
#declare IceFreeboard = 0.110;

camera {
  location <0.0, 4.50, -13.8>
  look_at <0.0, 2.16, 0.0>
  angle 18.6
  right x*image_width/image_height
  up y
}

// The camera and the objects share a cool studio, with large neutral softboxes.
#declare KeyWhite = rgb <0.92, 0.97, 1.00>;
#declare FillWhite = rgb <0.99, 0.99, 1.00>;
light_source { <-4.0, 6.0, -3.7> color KeyWhite*1.16
  area_light <3.25,0,0>, <0,2.7,1.3>, 3, 3 adaptive 1 jitter
}
light_source { <3.8, 5.0, 1.2> color FillWhite*0.86
  area_light <2.2,0,0>, <0,3.0,-0.5>, 3, 3 adaptive 1 jitter shadowless
}
light_source { <0.5, 6.9, 3.9> color KeyWhite*0.66
  area_light <4.2,0,0>, <0,0,2.1>, 3, 3 adaptive 1 jitter shadowless
}
light_source { <0, 2.7, -9> color FillWhite*0.19 shadowless }

#macro Reflector(Mid, Size, Rotation, Value)
  box {
    -0.5, 0.5 scale Size rotate Rotation translate Mid
    pigment { color rgb Value }
    finish { emission 1 diffuse 0 }
    no_image no_shadow
  }
#end

Reflector(<-5.3,3.2,-1.7>, <0.04,5.7,1.55>, <0,7,-8>, <1.23,1.30,1.38>)
Reflector(< 4.6,3.6, 0.8>, <0.04,5.0,1.00>, <0,2, 6>, <1.35,1.42,1.50>)
Reflector(< 0.4,6.8, 2.0>, <4.50,0.05,1.90>, <0,0,0>, <1.45,1.53,1.65>)

sky_sphere {
  pigment {
    gradient y
    color_map {
      [0.00 color rgb <0.060, 0.084, 0.108>]
      [0.55 color rgb <0.130, 0.172, 0.220>]
      [1.00 color rgb <0.345, 0.405, 0.455>]
    }
  }
}

// A continuous studio sweep removes the horizon behind the glass.
#declare Sweep = texture {
  pigment {
    spherical
    color_map {
      [0.0 color rgb <0.039,0.052,0.070>]
      [0.5 color rgb <0.053,0.077,0.106>]
      [1.0 color rgb <0.137,0.185,0.246>]
    }
    scale <6.0,4.5,6.0>
    translate <0,3.9,5.2>
  }
  finish { diffuse 0.31 emission 0.34 reflection { 0.003,0.024 } roughness 0.080 specular 0.13 }
}

#macro SweepStrip(From, FromNormal, To, ToNormal)
  #local Extent = x*25;
  smooth_triangle {
    From-Extent, FromNormal, From+Extent, FromNormal, To+Extent, ToNormal
  }
  smooth_triangle {
    From-Extent, FromNormal, To+Extent, ToNormal, To-Extent, ToNormal
  }
#end

mesh {
  #local CurveStart = z*2.0;
  #local CurveRadius = 3.3;
  #local Steps = 32;
  #local I = 0;
  SweepStrip(-z*20, y, CurveStart, y)
  #while (I < Steps)
    #local ThetaA = pi/2*I/Steps;
    #local ThetaB = pi/2*(I+1)/Steps;
    #local NormalA = <0,cos(ThetaA),-sin(ThetaA)>;
    #local NormalB = <0,cos(ThetaB),-sin(ThetaB)>;
    SweepStrip(CurveStart+CurveRadius*(y-NormalA), NormalA,
               CurveStart+CurveRadius*(y-NormalB), NormalB)
    #local I = I+1;
  #end
  SweepStrip(CurveStart+CurveRadius*(y+z), -z, y*20+(CurveRadius+2.0)*z, -z)
  texture { Sweep }
}

// The glass is a single lathed profile with rounded foot, inner heel and rolled lip.
lathe {
  cubic_spline
  29,
  <0.000,0.012>, <0.000,0.012>, <0.350,0.012>,
  <0.950,0.012>, <1.280,0.014>, <1.425,0.028>,
  <1.493,0.078>, <1.519,0.161>, <1.522,0.260>,
  <1.554,0.800>, <1.602,1.900>, <1.650,3.000>, <1.696,4.108>,
  <1.700,4.174>, <1.676,4.212>, <1.635,4.219>, <1.603,4.201>,
  <1.593,4.151>, <1.590,4.050>, <1.543,3.000>, <1.498,1.900>,
  <1.455,0.825>, <1.426,0.434>, <1.345,0.330>,
  <1.240,0.320>, <0.960,0.320>, <0.300,0.320>, <0.0,0.320>, <0.0,0.320>
  pigment { color rgbf <0.983,0.996,1.000,0.998> }
  finish {
    ambient 0 diffuse 0
    specular 0.48 roughness 0.007
    reflection { 0.009, 0.47 fresnel on }
    conserve_energy
  }
  interior { ior 1.50 }
  hollow
}

// The liquid meets the glass from inside. The curling last 2 mm are the meniscus.
lathe {
  cubic_spline
  19,
  <0.000,0.314>, <0.000,0.314>, <0.500,0.313>, <1.230,0.314>,
  <1.349,0.322>, <1.430,0.423>, <1.461,0.824>,
  <1.504,1.900>, <1.550,3.000>, <1.568,3.460>,
  <1.570,3.558>, <1.562,3.589>, <1.543,3.558>,
  <1.511,3.528>, <1.467,3.509>, <1.383,3.500>,
  <1.225,3.500>, <0.000,3.500>, <0.000,3.500>
  pigment { color rgbf <0.988,0.997,1.000,0.999> }
  finish {
    ambient 0 diffuse 0
    specular 0.73 roughness 0.008
    reflection { 0.0, 0.47 fresnel on }
    conserve_energy
  }
  interior { ior 1.333 }
  hollow
}

#declare IceSkin = texture {
  pigment {
    bozo
    turbulence 0.36
    color_map {
      [0.00 color rgbf <0.973,0.988,1.000,0.979>]
      [0.41 color rgbf <0.969,0.989,1.000,0.925>]
      [0.70 color rgbf <0.947,0.977,1.000,0.782>]
      [1.00 color rgbf <0.936,0.968,1.000,0.555>]
    }
    scale <0.14,0.29,0.18>
  }
  normal {
    average
    normal_map {
      [0.70 bumps 0.11 scale <0.21,0.27,0.21>]
      [0.30 bumps 0.038 scale <0.020,0.048,0.019>]
    }
  }
  finish {
    ambient 0.09 diffuse 0.75
    specular 0.69 roughness 0.020
    reflection { 0.005, 0.82 fresnel on }
    conserve_energy
  }
}

#macro IceCube(SeedValue, Spin, Rock, Position)
  #local Half = CubeSide/2;
  #local RNG = seed(SeedValue);
  #local CloudCenter = <-0.12+rand(RNG)*0.23, -0.14+rand(RNG)*0.18, -0.11+rand(RNG)*0.22>;
  union {
    object {
      Round_Box_Merge(<-Half,-Half,-Half>, <Half,Half,Half>, CubeRadius)
      texture { IceSkin }
      hollow
      interior {
        ior 1.310
        media {
          method 3 samples 9
          emission rgb <1.61,1.72,1.82>
          absorption rgb <0.58,0.58,0.58>
          density {
            spherical
            warp { turbulence 0.59 octaves 4 lambda 2.04 omega 0.54 }
            density_map {
              [0.00 rgb 0.11]
              [0.32 rgb 0.19]
              [0.51 rgb 0.38]
              [0.65 rgb 0.72]
              [0.84 rgb 0.96]
              [1.00 rgb 1.25]
            }
            scale <0.56,0.78,0.54>
            rotate <11,-23,15>
            translate CloudCenter
          }
        }
      }
    }
    // Air inclusions share the same material distribution in both modeled cubes.
    #local K = 0;
    #while (K < 106)
      #local B = <rand(RNG)-0.5,rand(RNG)-0.5,rand(RNG)-0.5>;
      #if (vlength(B) < 0.51)
        #local S = 0.0027+0.011*pow(rand(RNG),2.8);
        sphere {
          0, 1
          scale <S, S*(0.9+2.7*rand(RNG)), S*(0.8+0.36*rand(RNG))>
          rotate <rand(RNG)*16, 0, rand(RNG)*28-14>
          translate B*<0.85,0.96,0.80>+CloudCenter*0.45
          pigment { color rgbf <0.92,0.97,1.0,0.985> }
          finish { ambient 0.04 diffuse 0.13 specular 0.72 roughness 0.033 reflection { 0.010,0.31 fresnel on } conserve_energy }
          interior { ior 1.0 }
        }
      #end
      #local K = K+1;
    #end
    rotate y*Spin
    rotate Rock
    translate Position
  }
#end

IceCube(129, -17, <4,0,-8>, <-0.36, WaterLevel-CubeSide/2+IceFreeboard, -0.12>)
IceCube(914,  19, <0,0, 0>, < 0.26, GlassBottom+CubeSide/2, -0.34>)
