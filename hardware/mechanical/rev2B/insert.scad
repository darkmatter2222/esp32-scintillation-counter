// Local axes u, v, w = donor length X, depth below lid D, and donor width Y (mm).
// Optical parts use the same axes, offset [8,12,55]. Nominal lower shell only.
part="assembly";
$fn=64; eps=.04;
can_d=29;can_l=46;window_d=24;recess=.25;mounted_sensor=.75;grease_gap=.10;
board_face=mounted_sensor-recess+grease_gap;
carrier_length=194;carrier_width=108;stud_depth=40;stock=3;
module mount_centers(){for(x=[9,73],y=[17,41])translate([x,y,0])children();}
module stops(){for(x=[26,57])translate([x,29,0])children();}
module head(){translate([8,12,55])children();}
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
   mount_centers() {
    cylinder_at(16.9,8,6.2); // Blind boss behind the optical wall.
    cylinder_at(22.95,21,1.45); // Front catch, ends at Y=79.4.
    cylinder_at(24.35,7.7,.65); // Compression sleeve seat, Y=80.
   }
   stops()cylinder_at(22.95,6,7.05);

  }
  mount_centers()cylinder_at(18.4,2.5,6.8);
  corners()cylinder_at(-2.1,2.7,25.3);
  corners()cylinder_at(3,5.2,20.1); // accessible recessed screw seat
  box(62.5,62.8,7,16,3.4,8); // Short harness exits upper side, away from the bank.

  // recessed rectangular face seal along outer flange
  difference(){box(-5.4,-5.4,-2.1,90.8,70.8,.85);box(-4.1,-4.1,-2.2,88.2,68.2,1.1);}
 }
}

module rings(od,id,z,h){difference(){cylinder_at(z,od,h);cylinder_at(z-.04,id,h+.08);}}
module flexure(){
 // Snap waist into the fixed spine. Three curved TPU spokes suspend the inner hub.
 difference(){
  union(){
   rings(15.85,13.2,0,3);
   rings(18.2,13.2,-.8,.85);rings(18.2,13.2,2.95,.85);
   rings(8,4.9,-1,5);
   for(a=[0,120,240])for(i=[0:7])hull()
    for(j=[i,i+1])rotate([0,0,a+j*6])
     translate([3.55+.42*j,0,1.5])cylinder_at(-.72,1.35,1.44);
  }
  cylinder_at(-1.1,4.9,5.2);
 }
}
module retainer(){ // Sleeve bears on its central shoulder. Disc clears fixed lip.
 difference(){
  union(){cylinder_at(0,7.7,.75);cylinder_at(.71,21,1.55);}
  cylinder_at(-.05,3.4,2.5);
 }
}
module dig_holes(){for(u=[4,56],v=[4,56])translate([19+v,11+u,0])children();}
module fixed(blank=true){
 difference(){
  union(){
   // Transfer stock in XY at D=40. Area around moving assembly and cables stays open.
   difference(){
    box(0,stud_depth,0,carrier_length,stock,carrier_width);
    box(-.1,stud_depth-.1,44,97.1,stock+.2,37.1);
    box(-.1,stud_depth-.1,-.1,63.1,stock+.2,45);
    box(-.1,stud_depth-.1,88.4,83,stock+.2,20);
    difference(){if(blank)difference(){
     box(100,stud_depth+stock-.35,8,86,.5,92);
     box(100.7,stud_depth+stock-.4,8.7,84.6,.7,90.6);
    }else box(100,stud_depth-.1,8,86,stock+.2,92);
     for(x=[118,163])box(x,stud_depth-.3,6,9,stock+1,96);
    }
    for(x=[118.5,163.5],w=[10,96])box(x,stud_depth-.1,w,8,stock+.2,2.4);
   }
   box(3,8,81,98,67,3);
   // Right-hand web reinforces the T junction behind the cassette.
   hull(){box(97,39,70,4,4,12);box(97,22,81,4,21,2);}
   dig_holes()cylinder_at(83.9,6.8,6.6);
  }
  head()mount_centers()cylinder_at(25.9,16,3.2);
  head()mount_centers()cylinder_at(29,24.4,4.6); // Clear the moving rear catch in the transfer stock.
  head()stops()cylinder_at(25.9,8,6);
  dig_holes()cylinder_at(85.2,2.5,5.45);
 }
}
module moving(){head(){cup();head_plate();hood();}}
module rubber(){head()mount_centers()translate([0,0,26])flexure();}
module caps(){head()mount_centers()translate([0,0,30])retainer();}
module analog_envelope(){head(){
 box(0,0,board_face+.01,80,60,1.6);
 box(24.5,19.5,board_face-mounted_sensor+.01,7,7,mounted_sensor);
 box(57.3,46.3,board_face+1.61,15.4,9.4,14);
 post(46,51,board_face+1.61,8,6.2);
 difference(){post(28,23,-can_l,can_d,can_l);post(28,23,-recess,window_d,recess+.1);}
}}
module digital_envelope(){
 box(19,11,90.51,60,60,1.6);
 box(19.44,31.54,92.11,21.12,18.92,5);
 box(54.27,14.22,92.11,15.45,8.56,14);
 box(45,35.8,92.11,3.2,11,16);
}
module assembly(){fixed(false);moving();rubber();caps();analog_envelope();digital_envelope();}
if(part=="assembly")assembly();
if(part=="cup")translate([-28,-23,can_l+5])cup();
if(part=="plate")translate([0,0,7])head_plate();
if(part=="hood")translate([0,0,2])hood();
if(part=="spring")translate([0,0,1])flexure();
if(part=="retainer")retainer();
if(part=="carrier")translate([0,0,-8])rotate([90,0,0])fixed();
if(part=="template")linear_extrude(.8)projection(cut=true)translate([0,0,-41.5])rotate([90,0,0])fixed(false);
if(part=="rest-check")union(){
 intersection(){moving();fixed();}
 intersection(){analog_envelope();moving();}
 intersection(){digital_envelope();fixed();}
 intersection(){rubber();moving();}
 intersection(){fixed();caps();}
}
if(part=="travel-check") intersection(){
 fixed(false);
 for(i=[0:45:315],w=[-.7,.7])translate([.9*cos(i),.9*sin(i),w])
  render()union(){moving();caps();}
}
