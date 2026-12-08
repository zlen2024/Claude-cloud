import * as T from '/three.module.js';

const renderer=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
renderer.setSize(780,376);
renderer.setClearColor(0x141e34);
document.body.appendChild(renderer.domElement);
const scene=new T.Scene();
const cam=new T.OrthographicCamera(-6.4,6.4,3.08,-3.08,.1,50);
const model=new T.Group();
scene.add(model, new T.HemisphereLight(0xfff5e8,0x667ab0,2.25));
const light=new T.DirectionalLight(0xffffff,2.1);
light.position.set(1,7,4);
scene.add(light);

function layer(name, color, dims, at) {
  const geom=new T.BoxGeometry(...dims);
  const mesh=new T.Mesh(geom,new T.MeshStandardMaterial({color,roughness:.8}));
  mesh.position.set(...at);
  mesh.name=name;
  model.add(mesh);
  const edge=new T.LineSegments(new T.EdgesGeometry(geom),new T.LineBasicMaterial({color:0x12253d}));
  edge.position.copy(mesh.position);
  model.add(edge);
  return {mesh,edge};
}
layer('Substrat jenis p',0xa34e60,[8,1.05,3.4],[0,-.65,0]);
layer('Source n+',0x42ba9d,[2.15,.47,3.0],[-2.65,-.14,0]);
layer('Drain n+',0x42ba9d,[2.15,.47,3.0],[2.65,-.14,0]);
layer('Oksida gate',0x60a6f1,[3.16,.16,3.05],[0,.21,0]);
layer('Elektrod gate',0xe4ab4f,[3.18,.61,3.04],[0,.59,0]);
const channel=layer('Saluran inversi konseptual',0x8aff85,[3.18,.13,3.0],[0,.028,0]);
window.drawMOS=i=>{
  const angle= i < 16 ? -.44+.9*(i/15) : .46-.7*((i-16)/15);
  cam.position.set(10*Math.sin(angle),6.1,10*Math.cos(angle));
  cam.lookAt(0,-.16,0);
  channel.mesh.visible=i>=16;
  channel.edge.visible=i>=16;
  renderer.render(scene,cam);
};
window.drawMOS(0);
