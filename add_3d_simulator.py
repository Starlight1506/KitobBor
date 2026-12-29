from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# Eski 3D kodni olib tashlash
old_3d_start = c.find("// ===== 3D KORIDOR =====\nlet kb3dPos")
if old_3d_start != -1:
    old_3d_end = c.find("function renderAlphaGallery()", old_3d_start)
    if old_3d_end != -1:
        c = c[:old_3d_start] + c[old_3d_end:]
        print("✓ Eski 3D kod olib tashlandi")

# Yangi 3D simulator kodini qo'shish
new_3d_code = '''// ===== 3D KUTUBXONA SIMULATOR =====
const kb3 = { scene:null, camera:null, renderer:null, player:null, books:[], keys:{}, raycaster:new THREE.Raycaster(), hovered:null, inited:false };

function init3DSimulator() {
  if (kb3.inited) return;
  if (typeof THREE === "undefined") return;
  if (!state.books || state.books.length === 0) { setTimeout(init3DSimulator, 800); return; }
  
  const stage = document.getElementById("kb3d-stage");
  if (!stage) return;
  kb3.inited = true;
  
  const W = stage.clientWidth, H = stage.clientHeight;
  
  // Scene
  kb3.scene = new THREE.Scene();
  kb3.scene.background = new THREE.Color(0x0b3028);
  kb3.scene.fog = new THREE.Fog(0x0b3028, 15, 50);
  
  // Camera
  kb3.camera = new THREE.PerspectiveCamera(60, W/H, 0.1, 100);
  kb3.camera.position.set(0, 2.5, 8);
  
  // Renderer
  kb3.renderer = new THREE.WebGLRenderer({ antialias: true });
  kb3.renderer.setSize(W, H);
  kb3.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  kb3.renderer.shadowMap.enabled = true;
  stage.appendChild(kb3.renderer.domElement);
  
  // Lighting
  const ambient = new THREE.AmbientLight(0xfff2dd, 0.4);
  kb3.scene.add(ambient);
  
  const spot1 = new THREE.SpotLight(0xffd9a0, 80, 30, Math.PI/4, 0.5);
  spot1.position.set(0, 6, 0);
  spot1.castShadow = true;
  kb3.scene.add(spot1);
  
  const spot2 = new THREE.SpotLight(0xffb45e, 60, 25, Math.PI/4, 0.5);
  spot2.position.set(0, 6, -10);
  kb3.scene.add(spot2);
  
  // Floor
  const floorGeo = new THREE.PlaneGeometry(20, 60);
  const floorMat = new THREE.MeshStandardMaterial({ color: 0x6b4a2f, roughness: 0.85 });
  const floor = new THREE.Mesh(floorGeo, floorMat);
  floor.rotation.x = -Math.PI/2;
  floor.receiveShadow = true;
  kb3.scene.add(floor);
  
  // Ceiling
  const ceilGeo = new THREE.PlaneGeometry(20, 60);
  const ceilMat = new THREE.MeshStandardMaterial({ color: 0x081f1a });
  const ceil = new THREE.Mesh(ceilGeo, ceilMat);
  ceil.rotation.x = Math.PI/2;
  ceil.position.y = 6;
  kb3.scene.add(ceil);
  
  // Back wall
  const wallGeo = new THREE.PlaneGeometry(20, 6);
  const wallMat = new THREE.MeshStandardMaterial({ color: 0x0b3028 });
  const backWall = new THREE.Mesh(wallGeo, wallMat);
  backWall.position.set(0, 3, -25);
  kb3.scene.add(backWall);
  
  // Shelves (chap va o'ng)
  const woodMat = new THREE.MeshStandardMaterial({ color: 0x7a4f28, roughness: 0.72 });
  const shelfWidth = 8, shelfDepth = 0.6, shelfHeight = 5;
  
  function createShelf(xPos) {
    const shelf = new THREE.Group();
    // Asosiy javon
    const shelfGeo = new THREE.BoxGeometry(shelfWidth, shelfHeight, shelfDepth);
    const shelfMesh = new THREE.Mesh(shelfGeo, woodMat);
    shelfMesh.position.y = shelfHeight/2;
    shelfMesh.castShadow = true;
    shelfMesh.receiveShadow = true;
    shelf.add(shelfMesh);
    
    // Qavatlar (5 qavat)
    for (let i = 0; i < 5; i++) {
      const plankGeo = new THREE.BoxGeometry(shelfWidth + 0.1, 0.08, shelfDepth + 0.1);
      const plank = new THREE.Mesh(plankGeo, woodMat);
      plank.position.y = i * 1 + 0.1;
      shelf.add(plank);
    }
    
    shelf.position.set(xPos, 0, -12);
    kb3.scene.add(shelf);
    return shelf;
  }
  
  const leftShelf = createShelf(-5);
  const rightShelf = createShelf(5);
  
  // Kitoblar (alifbo tartibida)
  const sortedBooks = state.books.slice().sort((a, b) => a.title.localeCompare(b.title));
  const booksPerShelf = Math.ceil(sortedBooks.length / 2);
  const leftBooks = sortedBooks.slice(0, booksPerShelf);
  const rightBooks = sortedBooks.slice(booksPerShelf);
  
  function createBookMesh(book, x, y, z, parent) {
    const bookGeo = new THREE.BoxGeometry(0.6, 0.85, 0.4);
    const canvas = document.createElement("canvas");
    canvas.width = 128;
    canvas.height = 256;
    const ctx = canvas.getContext("2d");
    
    // Kitob muqovasi
    const isGold = book.id % 2 === 0;
    ctx.fillStyle = isGold ? "#16304b" : "#0f2236";
    ctx.fillRect(0, 0, 128, 256);
    ctx.strokeStyle = "#c9a85b";
    ctx.lineWidth = 4;
    ctx.strokeRect(8, 8, 112, 240);
    
    // Matn
    ctx.save();
    ctx.translate(64, 128);
    ctx.rotate(-Math.PI/2);
    ctx.fillStyle = "#f5f1e7";
    ctx.font = "bold 20px Georgia";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    const title = book.title.slice(0, 20);
    ctx.fillText(title, 0, -30);
    ctx.fillStyle = "#c9a85b";
    ctx.font = "14px sans-serif";
    ctx.fillText(book.author.slice(0, 15), 0, 30);
    ctx.restore();
    
    const tex = new THREE.CanvasTexture(canvas);
    const bookMat = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.6 });
    const bookMesh = new THREE.Mesh(bookGeo, bookMat);
    bookMesh.position.set(x, y, z);
    bookMesh.castShadow = true;
    bookMesh.userData = { bookId: book.id, title: book.title };
    parent.add(bookMesh);
    kb3.books.push(bookMesh);
  }
  
  // Chap javonga kitoblar
  let bookIdx = 0;
  for (let row = 0; row < 5; row++) {
    for (let col = 0; col < 8; col++) {
      if (bookIdx < leftBooks.length) {
        const x = -3.5 + col * 0.9;
        const y = row * 1 + 0.5;
        const z = -11.7;
        createBookMesh(leftBooks[bookIdx], x, y, z, leftShelf);
        bookIdx++;
      }
    }
  }
  
  // O'ng javonga kitoblar
  bookIdx = 0;
  for (let row = 0; row < 5; row++) {
    for (let col = 0; col < 8; col++) {
      if (bookIdx < rightBooks.length) {
        const x = -3.5 + col * 0.9;
        const y = row * 1 + 0.5;
        const z = -12.3;
        createBookMesh(rightBooks[bookIdx], x, y, z, rightShelf);
        bookIdx++;
      }
    }
  }
  
  // Player (bola)
  const playerGeo = new THREE.CapsuleGeometry(0.4, 1.2, 4, 8);
  const playerMat = new THREE.MeshStandardMaterial({ color: 0xb89444 });
  kb3.player = new THREE.Mesh(playerGeo, playerMat);
  kb3.player.position.set(0, 1, 5);
  kb3.player.castShadow = true;
  kb3.scene.add(kb3.player);
  
  // Input
  window.addEventListener("keydown", e => { kb3.keys[e.key.toLowerCase()] = true; });
  window.addEventListener("keyup", e => { kb3.keys[e.key.toLowerCase()] = false; });
  
  // Hover
  const tip = document.getElementById("kb3d-tip");
  stage.addEventListener("mousemove", e => {
    const rect = stage.getBoundingClientRect();
    const mouse = new THREE.Vector2(
      ((e.clientX - rect.left) / rect.width) * 2 - 1,
      -((e.clientY - rect.top) / rect.height) * 2 + 1
    );
    kb3.raycaster.setFromCamera(mouse, kb3.camera);
    const intersects = kb3.raycaster.intersectObjects(kb3.books);
    if (intersects.length > 0) {
      const obj = intersects[0].object;
      if (kb3.hovered !== obj) {
        if (kb3.hovered) kb3.hovered.scale.set(1, 1, 1);
        kb3.hovered = obj;
        kb3.hovered.scale.set(1.15, 1.15, 1.15);
      }
      tip.innerHTML = "📖 " + obj.userData.title.slice(0, 30) + '<br><span style="color:#c9a85b">E tugmasini bosing</span>';
      tip.style.left = (e.clientX - rect.left) + "px";
      tip.style.top = (e.clientY - rect.top) + "px";
      tip.classList.add("show");
    } else {
      if (kb3.hovered) {
        kb3.hovered.scale.set(1, 1, 1);
        kb3.hovered = null;
      }
      tip.classList.remove("show");
    }
  });
  
  // Click yoki E tugmasi
  stage.addEventListener("click", () => {
    if (kb3.hovered) openBookDetailById(kb3.hovered.userData.bookId);
  });
  
  // Loop
  const speed = 0.08;
  function animate() {
    requestAnimationFrame(animate);
    
    // Player harakati
    let dx = 0, dz = 0;
    if (kb3.keys["w"] || kb3.keys["arrowup"]) dz -= speed;
    if (kb3.keys["s"] || kb3.keys["arrowdown"]) dz += speed;
    if (kb3.keys["a"] || kb3.keys["arrowleft"]) dx -= speed;
    if (kb3.keys["d"] || kb3.keys["arrowright"]) dx += speed;
    
    // Collision (chegaralar)
    const newX = kb3.player.position.x + dx;
    const newZ = kb3.player.position.z + dz;
    if (Math.abs(newX) < 8) kb3.player.position.x = newX;
    if (newZ > -20 && newZ < 10) kb3.player.position.z = newZ;
    
    // Camera follow
    kb3.camera.position.x = kb3.player.position.x;
    kb3.camera.position.y = kb3.player.position.y + 1.5;
    kb3.camera.position.z = kb3.player.position.z + 5;
    kb3.camera.lookAt(kb3.player.position);
    
    kb3.renderer.render(kb3.scene, kb3.camera);
  }
  animate();
  
  // Resize
  window.addEventListener("resize", () => {
    const w = stage.clientWidth, h = stage.clientHeight;
    kb3.camera.aspect = w / h;
    kb3.camera.updateProjectionMatrix();
    kb3.renderer.setSize(w, h);
  });
}
'''

# escapeHtml oldiga qo'shish
em = c.find("function escapeHtml(str)")
if em != -1:
    c = c[:em] + new_3d_code + "\n" + c[em:]
    print("✓ Yangi 3D simulator kodi qo'shildi")

# loadBooks ichida chaqirish
old_load = "renderBooks(); initTheme();"
new_load = "renderBooks(); initTheme(); if (typeof init3DSimulator === 'function') init3DSimulator();"
if old_load in c:
    c = c.replace(old_load, new_load, 1)
    print("✓ loadBooks: init3DSimulator chaqiruvi qo'shildi")

F.write_text(c, encoding="utf-8")
print("\n✅ 3D simulator tayyor!")
