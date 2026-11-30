include <insert.scad>

module pcb(l,w,h){difference(){cube([l,w,h]);for(x=[4,l-4],y=[4,w-4])post(x,y,-.1,3.2,h+.2);}}
module scene_part(n){
 if(n=="carrier")difference(){fixed(false);for(x=[90,190],w=[5,99])translate([x,38,w])rotate([-90,0,0])cylinder(d=3.4,h=7);}
 if(n=="cup")head()cup();if(n=="plate")head()head_plate();if(n=="hood")head()hood();
 if(n=="spring")rubber();if(n=="caps")caps();
 if(n=="can")head()difference(){post(28,23,-46,29,46);post(28,23,-45,26,43.8);post(28,23,-1.25,24,1.3);}
 if(n=="crystal")head()post(28,23,-26.25,25,25);
 if(n=="window")head()post(28,23,-1.25,24,1);
 if(n=="sipm")head()box(24.5,19.5,-.15,7,7,.75);
 if(n=="analog")head()translate([0,0,board_face])pcb(80,60,1.6);
 if(n=="digital")translate([19,11,90.5])pcb(60,60,1.6);
 if(n=="sleeve")head()mount_centers()rings(5,3.2,25,5);
 if(n=="pad")head()post(28,23,-48,26,2);
}
if(part=="view")intersection(){
 scene_part(item);
 if(section)box(36,-50,-50,230,230,230);else box(-10,-50,-50,260,230,230);
}
if(part=="detail")intersection(){scene_part(item);box(17,16.8,74.3,13,24.4,15.9);}
