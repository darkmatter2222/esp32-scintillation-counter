// Rev A1 mechanical fit study. All dimensions in mm.
// Command line example: openscad -D 'part="tray"' -o tray.stl enclosure.scad
part="assembly";
can_d=29; can_l=46; window_d=24; window_recess=.25;   // Pending vendor drawing
rim_aperture=25.4; guide_d=12; guide_t=2; grease_each=.075;
pcb_top=34; sipm_h=.65; contact=pcb_top+sipm_h;
seat=contact+2*grease_each+guide_t-window_recess;
deck_bottom=34.75; deck_top=38.8; cx=28; cy=23; hood_bore=can_d+1.6;
foam_free=3; foam_squeeze=.4; roof=seat+can_l+foam_free-foam_squeeze;
$fn=80; eps=.025;
assert(rim_aperture>=window_d+.4 && can_d-rim_aperture>=1.6,"Confirm rim bearing surface");
assert(seat-deck_bottom>=1.4 && seat<deck_top,"Recheck axial stack");
assert(window_recess>=0 && guide_d>=10,"Recheck optical stack");
outer=[[-5,-4],[70,-4],[-5,52],[70,52]];
cappts=[for(a=[0,120,240]) [cx+24*cos(a),cy+24*sin(a)]];
ah=[[4,4],[61,4],[4,44],[61,44]];
dh=[[10.5,-2],[54.5,-2],[10.5,30],[54.5,30]];
module at(p,z){translate([p[0],p[1],z]) children();}
module pin(p,z,r,h){at(p,z)cylinder(r=r,h=h);}
module shell(x,y,w,d,r,z,h){hull() for(i=[x+r,x+w-r],j=[y+r,y+d-r])pin([i,j],z,r,h);}
module ring(p,z,od,id,h){difference(){pin(p,z,od/2,h);pin(p,z-eps,id/2,h+2*eps);}}
module disk(z,d,h){pin([cx,cy],z,d/2,h);}
module board(x,y,w,h,z,holes){difference(){shell(x,y,w,h,1,z,1.6);for(p=holes)pin(p,z-eps,1.6,1.7);}}
module tray(){
 difference(){
  union(){
   difference(){shell(-9,-8,83,64,5,0,deck_bottom);shell(-6.6,-5.6,78.2,59.2,3,2.8,50);}
   for(p=outer)pin(p,1,3.7,deck_bottom-1);
   for(p=dh)pin(p,2.5,3.2,4.3);
   // Board supports grow from the sidewalls above the digital board.
   for(p=ah)hull(){pin(p,22,3.3,10.4);pin([p[0]<30?-6:71,p[1]],22,3.3,10.4);}
  }
  for(p=outer)pin(p,deck_bottom-10,1.25,11);
  for(p=dh)pin(p,2,1.25,6);
  for(p=ah)pin(p,23,1.25,10);
  translate([24,-9,8.0])cube([15,6,8]);
  // Edge pocket for digital PCB; retain the front wall below the port.
  translate([6.0,-6.5,6.5])cube([53.0,1.1,2.15]);
 }
}
module deck(){
 difference(){
  union(){shell(-9,-8,83,64,5,deck_bottom,deck_top-deck_bottom);
   disk(deck_top-.1,hood_bore+4,6.3);}
  // Separate the optical locating pocket from the annular metal-rim seat.
  disk(deck_bottom-eps,guide_d+.5,12);
  disk(seat-.95,rim_aperture,14);
  disk(seat,hood_bore,16);
  for(p=outer)pin(p,deck_bottom-eps,1.65,7);
  for(p=ah)pin(p,deck_bottom-eps,3.25,1.6); // analog screw-head relief
  for(p=cappts)pin(p,deck_bottom+.5,1.25,8);
 }
}
module hood(){
 difference(){
  union(){disk(deck_top,hood_bore+9.4,roof+3-deck_top);
   hull(){disk(deck_top,hood_bore+6,3);for(p=cappts)pin(p,deck_top,3.3,3);}}
  disk(deck_top-eps,hood_bore+4.6,6.85); // overlapping opaque pilot
  disk(deck_top-eps,hood_bore,roof-deck_top+eps);
  for(p=cappts)pin(p,deck_top-eps,1.65,5);
 }
}
module digital(){board(6.5,-6,52,40,6.8,dh);}
module analog(){board(0,0,65,48,32.4,ah);}
module can(){difference(){disk(seat,can_d,can_l);disk(seat-eps,window_d,window_recess+1+eps);disk(seat+window_recess+1,26,40.8);}}
module window(){disk(seat+window_recess,window_d,1);}
module core(){disk(seat+window_recess+1,25,40);}
module reflector(){ring([cx,cy],seat+window_recess+1,26,25,40);}
module guide(){disk(contact+grease_each,guide_d,guide_t);}
module sensor(){translate([cx-3.5,cy-3.5,pcb_top])cube([7,7,sipm_h]);}
module seal(){ring([cx,cy],pcb_top,40,35,deck_bottom-pcb_top);}
module pad(){disk(seat+can_l,21,foam_free-foam_squeeze);}
module strips(){for(a=[0,120,240])translate([cx,cy,0])rotate([0,0,a])translate([can_d/2,-1.45,seat+2])cube([.8,2.9,5]);}
module upperstrips(){for(a=[0,120,240])translate([cx,cy,0])rotate([0,0,a])translate([can_d/2,-1.45,seat+can_l-9])cube([.8,2.9,6]);}
module block(x,y,z,w,d,h){translate([x,y,z])cube([w,d,h]);}
module modulepcb(){block(22.6,-5.8,8.6,17.8,21,1.6);}
module shield(){block(24,1,10.2,14,10,2.2);}
module usb(){difference(){block(26,-8.3,10.2,10,8.4,3.3);block(26.6,-8.4,10.7,8.8,7.2,2.3);}}
module jacks(){block(24.5,22,8.4,10,5,6);block(47,34.5,26.4,10,5,6);}
module harness(){
 for(i=[0:3])hullpath([[27+i,24,14],[34+i,26,21],[50+i,37,19],[50+i,37,26.4]],.5);
}
module hullpath(pts,r){for(i=[0:len(pts)-2])hull(){translate(pts[i])sphere(r,$fn=12);translate(pts[i+1])sphere(r,$fn=12);}}
module chips(){for(p=[[48,24],[49,12],[18,25],[55,12],[17,33]])at(p,30.4)cube([3,2.3,2],center=false);}
module screw(p,z,len){
 difference(){union(){pin(p,z-len,1.45,len);pin(p,z,2.7,1.8);}
  at(p,z+1)cylinder(r=1.15,h=1.2,$fn=6);}
}
module capscrews(){for(p=cappts)screw(p,deck_top+3,6);}
module deckscrews(){for(p=outer)screw(p,deck_top,10);}
module boardscrews(){for(p=ah)screw(p,pcb_top,6);for(p=dh)screw(p,8.4,6);}
module ids(n){
 if(n=="tray")tray();if(n=="deck")deck();if(n=="hood")hood();
 if(n=="analog")analog();if(n=="digital")digital();if(n=="can")can();if(n=="core")core();if(n=="reflector")reflector();
 if(n=="window")window();if(n=="guide")guide();if(n=="sensor")sensor();
 if(n=="seal")seal();if(n=="pad")pad();if(n=="strips")strips();if(n=="upperstrips")upperstrips();
 if(n=="modulepcb")modulepcb();if(n=="shield")shield();if(n=="usb")usb();
 if(n=="jacks")jacks();if(n=="harness")harness();if(n=="chips")chips();
 if(n=="capscrews")capscrews();if(n=="deckscrews")deckscrews();if(n=="boardscrews")boardscrews();
}
names=["tray","deck","hood","analog","digital","can","core","reflector","window","guide","sensor","seal","pad","strips","upperstrips","modulepcb","shield","usb","jacks","harness","chips","capscrews","deckscrews","boardscrews"];
if(part=="assembly")for(n=names)color(n=="can"?"silver":n=="analog"||n=="digital"?"seagreen":n=="guide"?"lightblue":n=="deck"?"teal":"dimgray")ids(n);
else if(part=="hood")translate([0,0,roof+3])rotate([180,0,0])hood(); // closed roof on bed
else if(part=="deck")translate([0,0,-deck_bottom])deck();
else if(part=="dummy-can")difference(){
 cylinder(d=can_d,h=can_l);
 translate([0,0,can_l-window_recess])cylinder(d=window_d,h=window_recess+eps);
} // Reference recessed face prints upward; turn it downward for checking.
else if(part=="dummy-analog")union(){
 board(0,0,65,48,0,ah);
 translate([cx-3.5,cy-3.5,1.6])cube([7,7,sipm_h]);
}
else ids(part);
