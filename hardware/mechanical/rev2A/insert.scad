// LF&C CD V-715 1A retrofit. All dimensions in mm. No factory hole locations assumed.
part="assembly";
$fn=80;
can_d=29; can_l=46; window_d=24; recess=.25;
mounted_sensor=.75; grease_gap=.10;
board_face=mounted_sensor-recess+grease_gap;
// Depth increases DOWN from the underside of the lid. Actual stud tips require transfer fit.
stud_depth=40; rim_depth=55; stock=3;
carrier_length=194; carrier_width=108; battery_start=100;
stud_face=rim_depth-stud_depth-stock; // axial length from front wall of cartridge to carrier is set below
bridge_seat=-stud_face;
digital_front=stud_depth-8-1.6;
blank_corner=4;
assert(bridge_seat < -7.5 && rim_depth-can_l-5>0);
assert(carrier_width>=107 && carrier_length>battery_start+20);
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
   hanger_bosses()cylinder_at(bridge_seat,9,-6.8-bridge_seat);
   analog_holes()cylinder_at(-2.1,7,board_face+2.1);
   post(28,23,-2.1,can_d+7,board_face+2.1);
  }
  post(28,23,-7.1,34.8,3.3); // pocket receives the cup spigot
  post(28,23,-7.1,can_d+.7,7.1);
  post(28,23,0,window_d+1,board_face+.2);
  rim(can_d+5,can_d+1,board_face-.60,.7);
  analog_holes()cylinder_at(board_face-5,2.5,5.1);
  nose_holes()cylinder_at(-7.1,2.5,4.6);
  hanger_bosses()cylinder_at(bridge_seat-.05,2.5,5.7);
  corners()cylinder_at(-6.2,2.0,4.4);
 }
}
module cylinder_at(z,d,h){translate([0,0,z])cylinder(d=d,h=h);}
module cup(){
 difference(){
  union(){
   post(28,23,-can_l-5,37,can_l-2);
   post(28,23,-10,52,3);post(28,23,-7.1,34,3.1);
  }
  post(28,23,-can_l-2,can_d+.65,can_l+1);
  // Two internal grooves capture 29 x 1 mm soft rings against the metal can wall.
  for(z=[-can_l+12,-17])post(28,23,z,can_d+1.70,1.5);
  rim(38.5,34.5,-7.75,.8);
  nose_holes()cylinder_at(-10.1,3.4,3.3);
 }
}
module hood(){
 difference(){
  union(){
   difference(){box(-6,-6,-2,92,72,25);box(-3,-3,-2.1,86,66,22.1);}
   corners()cylinder_at(-2,6,24);

  }
  corners()cylinder_at(-2.1,2.7,25.3);
  corners()cylinder_at(3,5.2,20.1); // accessible recessed screw seat
  box(62.5,62.8,7,16,3.4,8); // Short harness exits upper side, away from the bank.

  // recessed rectangular face seal along outer flange
  difference(){box(-5.4,-5.4,-2.1,90.8,70.8,.85);box(-4.1,-4.1,-2.2,88.2,68.2,1.1);}
 }
}

module hanger_bosses(){for(x=[-1,77],y=[3,53])translate([x,y,0])children();}
module at_head(){translate([6,6,rim_depth])children();}
module digital_pos(u,v){translate([39+v,108-u,0])children();}
module digital_holes(){for(u=[4,56],v=[4,56])digital_pos(u,v)children();}
module sheet_outline(){linear_extrude(stock)offset(r=blank_corner)
 translate([blank_corner,blank_corner])square([carrier_length-2*blank_corner,carrier_width-2*blank_corner]);}
// As supplied, the far half is transfer stock. Trim around ACTUAL four peg locations.
// Score lines on the underside suggest a battery opening; keep ribs to any interior peg.
module carrier(blank=true){
 difference(){
  union(){
   translate([0,0,stud_depth])sheet_outline();
   digital_holes()cylinder_at(stud_depth-8,7,8.1);
  }
  translate([6,6,0])hanger_bosses()cylinder_at(stud_depth-.1,3.4,stock+.2);
  digital_holes()cylinder_at(stud_depth-8.05,2.5,5.35);
  post(34,29,stud_depth-.1,42.5,stock+.2);
  // Passage for the PH-5 plug, outside the digital screw pillars.
  box(67,74,stud_depth-.1,17,9,stock+.2);
  cut_z=blank?stud_depth+stock-.35:stud_depth-.1;
  difference(){
   box(battery_start,8,cut_z,carrier_length-battery_start-8,carrier_width-16,stock+.3);
   if(blank)box(battery_start+.7,8.7,cut_z-.1,carrier_length-battery_start-9.4,carrier_width-17.4,stock+.5);
  }
 }
}
module digital_envelope(){
 color("teal")box(39,48,digital_front+.01,60,60,1.6-.02);
 box(39.44,68.5,digital_front-5,21.12,19,5);
 box(74.27,96.2,digital_front-14,15.45,8.56,14);
 box(65,73,digital_front-18,3.2,11,18);
}
module envelopes(){
 at_head(){
  difference(){post(28,23,-can_l,can_d,can_l);post(28,23,-recess,window_d,recess+.1);}
  box(0,0,board_face+.01,80,60,1.6);
  box(24.5,19.5,board_face-mounted_sensor+.01,7,7,mounted_sensor);
  box(57.3,46.3,board_face+1.61,15.4,9.4,14);
  post(46,51,board_face+1.61,8,6.2);
 }
 digital_envelope();
}
module prints(){at_head(){head_plate();cup();hood();}carrier();}
if(part=="plate")translate([0,0,-bridge_seat])head_plate();
if(part=="cup")translate([-28,-23,can_l+5])cup();
if(part=="hood")translate([0,0,23])rotate([180,0,0])hood();
// Print with the screw bosses pointing up. Retain visible access to the scored face after release.
if(part=="carrier")translate([0,carrier_width,stud_depth+stock])rotate([180,0,0])carrier();
if(part=="assembly"){prints();envelopes();}
if(part=="interference")intersection(){prints();envelopes();}
if(part=="joint-interference")union(){
 intersection(){head_plate();translate([0,0,-.01])cup();}
 intersection(){head_plate();translate([0,0,.01])hood();}
 intersection(){carrier();translate([0,0,.01])at_head(){head_plate();cup();hood();}}
}
// Transfer template fits a flat printer bed; use original board to mark holes on the print.
if(part=="template")linear_extrude(.8)projection(cut=true)
 translate([0,0,-stud_depth-stock/2])carrier(false);
