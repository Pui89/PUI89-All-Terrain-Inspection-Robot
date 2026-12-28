// PUI89 Sentinel quadruped inspection robot — envelope/kinematic concept
// Units mm. CONCEPT ONLY / NOT FOR MANUFACTURE. No actuator or joint model is validated.
$fn=32;
L=925; W=500; H=625; // midpoint of current preliminary envelope ranges
body_l=460; body_w=260; body_h=160; body_z=350;
module ref_envelope(){%color([0.1,0.35,0.7,0.07]) translate([-L/2,-W/2,0]) cube([L,W,H]);}
module link(a,b,d=42){hull(){translate(a)sphere(d=d);translate(b)sphere(d=d);}}
module leg(sx,sy){
 hip=[sx*190,sy*100,body_z+35];
 knee=[sx*325,sy*175,210];
 ankle=[sx*360,sy*200,35];
 link(hip,knee,48); link(knee,ankle,38);
 color("dimgray") translate(ankle) sphere(d=52);
 color("black") translate([ankle[0]-50,ankle[1]-40,0]) cube([100,80,20]);
}
module body(){color([0.08,0.16,0.25,0.75]) translate([-body_l/2,-body_w/2,body_z]) cube([body_l,body_w,body_h]);}
module sensor_mast(){color("silver") translate([-18,-18,body_z+body_h]) cube([36,36,80]);}
module sensor_head(){color("orange") translate([-65,-45,H-90]) cube([130,90,30]);}
module assembly(){
 ref_envelope(); body();
 leg(-1,-1);leg(-1,1);leg(1,-1);leg(1,1);
 sensor_mast();sensor_head();
}
assembly();
// L/W/H are midpoint envelope assumptions only; no mass, payload, gait, joint limits,
// actuator torque, foot pressure, slope, step, ingress or endurance is established.
