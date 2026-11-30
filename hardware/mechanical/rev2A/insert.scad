// LF&C CD V-715 1A retrofit. All dimensions in mm. No factory hole locations assumed.
part="assembly";
$fn=80;
can_d=29; can_l=46; window_d=24; recess=.25;
mounted_sensor=.75; grease_gap=.10;
board_face=mounted_sensor-recess+grease_gap;
front_origin=can_l+5;
digital_z=29; // Six mm insulating bosses above the outside of the optical hood.
case_length=200; case_width=110; // Ruler estimates at open rim only.
battery_boundary=case_length/2;
fit_width=103; fit_length=96; fit_height=72; // Includes planned short-lead allowance.
assert(fit_length <= battery_boundary);
assert(can_d>=window_d+3 && board_face>0 && board_face<2);
eps=.04;
module box(x,y,z,l,w,h){translate([x,y,z])cube([l,w,h]);}
module post(x,y,z,d,h){translate([x,y,z])cylinder(d=d,h=h);}
module rim(od,id,z,h){difference(){post(28,23,z,od,h);post(28,23,z-eps,id,h+2*eps);}}
module analog_holes(){for(x=[4,76],y=[4,56])translate([x,y,0])children();}
module corners(){for(x=[-2.4,82.4],y=[-2.4,62.4])translate([x,y,0])children();}
module nose_holes(){for(a=[0,120,240])translate([28+23*cos(a),23+23*sin(a),0])children();}
module head_plate(){
 difference(){
  union(){
   box(-6,-6,-7,92,72,5);
   box(-6,-6,-can_l+4,92,2.6,can_l-10); // broad insulated mounting foot
   analog_holes()cylinder_at(-2.1,7,board_face+2.1);
   post(28,23,-2.1,can_d+7,board_face+2.1);
  }
  post(28,23,-7.1,34.8,3.3); // pocket receives the cup spigot
  post(28,23,-7.1,can_d+.7,7.1);
  post(28,23,0,window_d+1,board_face+.2);
  rim(can_d+5,can_d+1,board_face-.60,.7);
  analog_holes()cylinder_at(board_face-5,2.5,5.1);
  nose_holes()cylinder_at(-7.1,2.5,4.6);
  corners()cylinder_at(-6.2,2.0,4.4);
 }
}
module cylinder_at(z,d,h){translate([0,0,z])cylinder(d=d,h=h);}
module cup(){
 difference(){
  union(){
   post(28,23,-can_l-5,39,can_l-2);
   post(28,23,-10,52,3);post(28,23,-7.1,34,3.1);
  }
  post(28,23,-can_l-2,can_d+.65,can_l+1);
  rim(38.5,34.5,-7.75,.8);
  nose_holes()cylinder_at(-10.1,3.4,3.3);
 }
}
module hood(){
 difference(){
  union(){
   difference(){box(-6,-6,-2,92,72,25);box(-3,-3,-2.1,86,66,22.1);}
   corners()cylinder_at(-2,6,24);
   digital_holes()cylinder_at(22.95,7,digital_z-22.95);
  }
  corners()cylinder_at(-2.1,2.7,25.3);
  corners()cylinder_at(3,5.2,20.1); // accessible recessed screw seat
  box(56,62.8,7,16,3.4,8); // Short harness exits upper side, away from the bank.
  digital_holes()cylinder_at(digital_z-5,2.5,5.1);
  // recessed rectangular face seal along outer flange
  difference(){box(-5.4,-5.4,-2.1,90.8,70.8,.85);box(-4.1,-4.1,-2.2,88.2,68.2,1.1);}
 }
}
// In local coordinates both boards run vertically. Digital F faces the rear of the hood.
// The digital USB opening points toward the end wall; use a low-profile right-angle plug.
module digital_holes(){for(u=[4,56],v=[4,56])translate([16+v,u-2,0])children();}
module upright(){multmatrix([[0,0,1,front_origin],[1,0,0,6],[0,1,0,6],[0,0,0,1]])children();}
module prints(){upright(){head_plate();cup();hood();}}
module envelopes(){
 upright(){
  color("gold")difference(){post(28,23,-can_l,can_d,can_l);post(28,23,-recess,window_d,recess+.1);}
  color("teal")box(0,0,board_face+.01,80,60,1.6);
  box(24.5,19.5,board_face-mounted_sensor+.01,7,7,mounted_sensor);
  box(57.3,46.3,board_face+1.61,15.4,9.4,14);
  post(46,51,board_face+1.61,8,6.2);
  color("teal")box(16,-2,digital_z+.01,60,60,1.6);
  box(16.44,18.54,digital_z+1.61,21.12,18.92,5);
  box(51.27,1.22,digital_z+1.61,15.45,8.56,14);
  box(41.8,22.8,digital_z+1.61,3.2,11,18); // J2 plus example plug
 }
}
if(part=="plate")translate([0,0,6])rotate([90,0,0])head_plate();
if(part=="cup")translate([-28,-23,can_l+5])cup();
if(part=="hood")translate([0,0,6])rotate([90,0,0])hood();
if(part=="assembly"){prints();envelopes();}
if(part=="interference")intersection(){prints();envelopes();}
if(part=="joint-interference")union(){
 intersection(){head_plate();translate([0,0,-.01])cup();}
 intersection(){head_plate();translate([0,0,.01])hood();}
}
// Place on proposed mounting pads. Ribs represent the full-height plate/hood across the bay.
if(part=="gauge")union(){
 difference(){cube([fit_width,fit_length,1.6]);box(2,2,-1,fit_width-4,fit_length-4,4);}
 for(x=[front_origin-7,front_origin+7,front_origin+21])box(x,0,0,1.2,92,fit_height);
 box(front_origin-7,0,fit_height-1.2,29.2,92,1.2);
}
