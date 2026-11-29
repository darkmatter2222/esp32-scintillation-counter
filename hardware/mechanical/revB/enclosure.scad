// Rev B first-article fit model. Nominal dimensions, not measured fit.
// Export with openscad -D 'part="tray"' -o tray.stl enclosure.scad
part="assembly";
can_d=29;can_l=46;window_d=24;window_recess=.25;
rim_aperture=25.4;guide_d=12;guide_t=2;grease_each=.075;
harness_depth=10; // Additional space below downward-facing analog J1 for plug and wire bend.
pcb_top=12;sipm_h=.65;contact=pcb_top+sipm_h;
seat=contact+2*grease_each+guide_t-window_recess;
deck_bottom=12.75;deck_top=16.8;cx=28;cy=23;hood_bore=can_d+1.6;
foam_free=3;foam_squeeze=.4;roof=seat+can_l+foam_free-foam_squeeze;
oled_gap=11.01;oled_bottom=pcb_top+oled_gap;oled_top=oled_bottom+1.2;
$fn=64;eps=.025;
ah=[[4,4],[76,4],[4,56],[76,56]];
dh=[[92,4],[144,4],[92,56],[144,56]];
oh=[[106.25,28],[129.75,28],[106.25,51.8],[129.75,51.8]];
outer=[[-1,-4],[82,-4],[-1,64],[82,64],[149,-4],[149,64]];
cappts=[for(a=[0,120,240])[cx+24*cos(a),cy+24*sin(a)]];
module at(p,z){translate([p[0],p[1],z])children();}
module pin(p,z,r,h){at(p,z)cylinder(r=r,h=h);}
module shell(x,y,w,d,r,z,h){hull()for(i=[x+r,x+w-r],j=[y+r,y+d-r])pin([i,j],z,r,h);}
module disk(z,d,h){pin([cx,cy],z,d/2,h);}
module ring(p,z,od,id,h){difference(){pin(p,z,od/2,h);pin(p,z-eps,id/2,h+2*eps);}}
module board(x,y,w,h,z,holes){difference(){translate([x,y,z])cube([w,h,1.6]);for(p=holes)pin(p,z-eps,1.6,1.7);}}
module tray(){difference(){union(){
 difference(){shell(-5,-8,158,76,4,-harness_depth,deck_bottom+harness_depth);shell(-2.6,-5.6,153.2,71.2,2,2.8-harness_depth,30+harness_depth);}
 for(p=concat(ah,dh))pin(p,2.6-harness_depth,3.2,7.8+harness_depth);
 for(p=concat(outer,[[89,-4],[89,64]]))pin(p,1-harness_depth,3.3,deck_bottom-1+harness_depth);
 }for(p=concat(ah,dh))pin(p,4,1.25,8);
 for(p=concat(outer,[[89,-4],[89,64]]))pin(p,5,1.25,10);
 // USB plug opening; connector on XIAO at global x118, board top12.
 translate([110.5,-9,12])cube([15,12,9]);
}}
module deck(){difference(){union(){shell(-5,-8,90,76,4,deck_bottom,deck_top-deck_bottom);disk(deck_top-.1,hood_bore+4,6.3);}
 disk(deck_bottom-eps,guide_d+.5,12);disk(seat-.95,rim_aperture,14);disk(seat,hood_bore,16);
 for(p=outer)if(p[0]<85)pin(p,deck_bottom-eps,1.65,7);
 for(p=ah)pin(p,deck_bottom-eps,3.25,1.6);
 for(p=cappts)pin(p,deck_bottom+.5,1.25,8);
 // Cable exits under the deck into the separate digital bay.
 translate([79,44,deck_bottom-1])cube([8,11,3]);
}}
module display_lid(){difference(){
 union(){
 difference(){shell(85,-8,68,76,3,deck_bottom,18);shell(87.4,-5.6,63.2,71.2,1,deck_bottom-eps,15.6);}
 for(p=[[89,-4],[149,-4],[89,64],[149,64]])pin(p,deck_bottom,3.3,18);
 }
 // Internal passage in the digital lid wall, aligned with the analog cable exit.
 translate([84,44,deck_bottom-eps])cube([5,11,5]);
 // Window clears glass; no load on display surface.
 translate([105.5,31,oled_top+2.5])cube([25,19,12]);
 translate([110.5,-9,12])cube([15,12,9]);
 for(p=[[89,-4],[149,-4],[89,64],[149,64]])pin(p,deck_bottom-eps,1.65,20);
}}
module spacer(){difference(){cylinder(d=4,h=oled_gap);translate([0,0,-eps])cylinder(d=2.2,h=oled_gap+2*eps);}}
module oled_dummy(){difference(){translate([104.25,26,oled_bottom])cube([27.5,27.8,1.2]);for(p=oh)pin(p,oled_bottom-eps,1,1.3);}
 translate([104.65,30.27,oled_top])cube([26.7,19.26,2.3]);
 translate([112.92,26.73,oled_bottom-2.5])cube([10.16,2.54,2.5]);}
module oled_guide(){// Removable asymmetrical cradle around PCB perimeter, keyed by header opening.
 difference(){translate([102.75,24.5,pcb_top])cube([30.5,30.8,oled_gap+1.2]);translate([104,25.75,pcb_top-eps])cube([28,28.3,oled_gap+2]);translate([111.7,23,pcb_top-eps])cube([12.6,6,oled_gap+2]);}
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

module analog(){board(0,0,80,60,10.4,ah);}
module digital(){board(88,0,60,60,10.4,dh);}
module sensor(){translate([cx-3.5,cy-3.5,pcb_top])cube([7,7,.65]);}
module dummy_can(){difference(){disk(seat,can_d,can_l);disk(seat-eps,window_d,window_recess+eps);}}
module assembly(){color("dimgray")tray();color("green")analog();color("darkgreen")digital();color("black")sensor();color("gray",.4)deck();color("silver",.5)dummy_can();color("black",.3)hood();color("blue")oled_dummy();color("gray",.3)display_lid();for(p=oh)at(p,pcb_top)color("white")spacer();color("black")oled_guide();}
assert(oled_gap>8.51,"Socket clearance");
assert(seat-deck_bottom>=1.4,"Rim shoulder thickness");
if(part=="tray")translate([0,0,harness_depth])tray();else if(part=="deck")translate([0,0,-deck_bottom])deck();
else if(part=="hood")translate([0,0,-deck_top])hood();
else if(part=="display-lid")translate([-85,0,-deck_bottom])display_lid();
else if(part=="oled-guide")translate([-102.75,-24.5,-pcb_top])oled_guide();
else if(part=="oled-spacer")spacer();
else if(part=="dummy-oled")translate([-104.25,-26,-oled_bottom+2.5])oled_dummy();
else if(part=="dummy-can")translate([-cx,-cy,-seat])dummy_can();
else if(part=="check-board-tray")intersection(){tray();translate([0,0,.01])union(){analog();digital();}}
// B.1 polarized reservoir body bound, including the rectangular base.
else if(part=="check-reservoir-tray")intersection(){tray();translate([46-4.2,51-4.2,10.4-6.2])cube([8.4,8.4,6.2]);}
else if(part=="check-display-lid")intersection(){display_lid();oled_dummy();}
else if(part=="check-crystal-deck")intersection(){dummy_can();deck();}
else assembly();
