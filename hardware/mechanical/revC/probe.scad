// Rev C probe, mm. Datum z=0 is the load-bearing metal rim of the can.
// Rear-facing view: analog front faces -Z, digital front faces +Z, rotated 180 degrees.
part="assembly";
$fn=120;
can_d=29; can_l=46; window_d=24; recess=.25;
mounted_sensor=.75; gap=.10;  // Measure actual populated height and window recess.
board_z=mounted_sensor-recess+gap;
foam_work=2; tipwall=4; tip=-can_l-foam_work-tipwall;
sensor=[-14,-6]; // analog (28,23) relative to board center (42,29)
analog_h=[[-17,-32],[11,35],[-37,7],[36,10]];
digital_h=[[4,31],[25,-17],[-30,-12],[-29,16]];
joint_angles=[15,135,255]; // external M3 pilots at R45
nose_angles=[0,120,240];
eps=.03;
module disk(d,z,h){translate([0,0,z]) cylinder(d=d,h=h);}
module ring(od,id,z,h){difference(){disk(od,z,h);disk(id,z-eps,h+2*eps);}}
module at_xy(v){translate([v[0],v[1],0])children();}
module polar(r,angles){for(a=angles)translate([r*cos(a),r*sin(a),0])children();}
module nose(){
 at_xy(sensor)difference(){
  union(){disk(39,tip,-8-tip);disk(53,-12,4);disk(34,-8.05,5.05);}
  disk(can_d+.65,tip+tipwall,-tip+3);
  // Five-mm spigot into shoulder; intermediate gasket on flat flange.
  ring(38.5,34.5,-8.75,.85);
  polar(23.5,nose_angles)disk(3.4,-12.1,4.3);
 }
}
module head(){
 difference(){
  union(){
   disk(96,-8,6);
   ring(96,83.4,-2.05,26.05);
   for(v=analog_h)at_xy(v)disk(7,-2.1,board_z+2.1);
   at_xy(sensor)disk(can_d+7,-2.1,board_z+2.1);
  }
  at_xy(sensor){
   disk(34.6,-8.1,5.4);
   disk(can_d+.8,-8.1,8.1); // metal rim stops at z=0
   disk(window_d+1,0,board_z+.1);
   // Flat black annular gasket around can aperture, under PCB.
   ring(can_d+5,can_d+1,board_z-.6,.7);
   polar(23.5,nose_angles)disk(2.5,-8.1,5.1);
  }
  for(v=analog_h)at_xy(v)disk(2.5,board_z-5,5.1);
  polar(45,joint_angles)disk(2.5,16,8.1);
  // Head seal under control body and axial spigot.
  ring(86.3,83.7,23.2,.9);
 }
}
module control(){
 difference(){
  union(){
   ring(83,78,19,5.1);   // opaque overlapping spigot enters head
   disk(96,24,4);
   ring(86,78,27.9,38.1);
   for(v=digital_h)at_xy(v)disk(6.6,27.9,6.1);
  }
  polar(45,joint_angles)disk(3.4,23.9,4.3);
  polar(45,joint_angles)disk(7,28,39);
  // Tangential slot near both J1s. Pot the cable through this entire floor.
  translate([24,19,26])rotate([0,0,-52])cube([16,8,5],center=true);
  for(v=digital_h)at_xy(v)disk(2.5,28.8,5.4);
  // USB cable boot passes through the shell to the module on the PCB.
  translate([-10,-48,33])cube([18,26,13.6]);
  polar(41,[30,150,270])disk(2.2,60,6.1);
 }
}
module lid(){
 difference(){
  union(){
   disk(86,66,3);
   ring(77.5,72,63,3.1);
   for(x=[-11.75,11.75],y=[-11.9,11.9])translate([x,y,0])disk(4.6,63.7,2.4);
  }
  translate([-12.75,-8,65.9])cube([25.5,16,3.3]);
  for(x=[-11.75,11.75],y=[-11.9,11.9])translate([x,y,0])disk(1.9,63.6,5.6);
  polar(41,[30,150,270])disk(2.8,65.9,3.3);
 }
}
module dummy_can(){
 difference(){disk(can_d,-can_l,can_l);disk(window_d,-recess,recess+.1);}
}
module board(d,z,holes){
 difference(){disk(d,z,1.6);for(v=holes)at_xy(v)disk(3.2,z-.1,1.8);}
}
module assembly(){
 color("#55575b")nose(); color("#595f68")head();
 color("#39404b")control();color("#76808a")lid();
}
if(part=="nose")translate([-sensor[0],-sensor[1],-tip])nose();
if(part=="head")translate([0,0,8])head();
if(part=="control")translate([0,0,-19])control();
if(part=="lid")translate([0,0,69])rotate([180,0,0])lid();
if(part=="dummy-can")translate([0,0,can_l])dummy_can();
if(part=="dummy-analog")board(82,0,analog_h);
module digital_blank(z){difference(){board(70,z,digital_h);translate([-10,-40,z-.1])cube([18,12.3,2]);}}
if(part=="dummy-digital")digital_blank(0);
if(part=="assembly")assembly();
// Component envelope checks use nominal height. Lift boards 0.01 mm off supports.
module populated(){
 board(82,board_z+.01,analog_h);
 at_xy(sensor)translate([-3.5,-3.5,board_z-mounted_sensor+.01])cube([7,7,mounted_sensor]);
 translate([23-7.7,22-4.7,board_z+1.6])cube([15.4,9.4,12]);
 translate([4,22,0])disk(8,board_z+1.6,6.2);
 digital_blank(34.01);
 translate([21-4.7,15-7.7,35.6])cube([9.4,15.4,12]);
 translate([-1-9.45,-17-10.56,35.6])cube([18.9,21.12,4]);
}
if(part=="check-pcb")intersection(){populated();union(){head();control();lid();}}
if(part=="check-can")intersection(){at_xy(sensor)translate([0,0,-.01])dummy_can();union(){head();nose();}}
