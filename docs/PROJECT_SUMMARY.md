# Blueyard Galaxy - WebGL Particle System

## 🌌 Project Overview

Blueyard Galaxy is a stunning **WebGL-based galaxy visualization** that creates an interactive 3D particle system simulating a beautiful cosmic environment. This project demonstrates advanced graphics programming techniques using Three.js and custom GLSL shaders to render 32,768 particles in a galaxy formation with real-time interactions.

## 🛠️ Technical Stack

### Core Technologies
- **Three.js** (v0.138.3) - 3D rendering engine and WebGL abstraction
- **WebGL/GLSL** - Custom vertex and fragment shaders for particle rendering
- **Parcel** (v2.4.0) - Modern build tool and bundler with GLSL support
- **JavaScript ES6+** - Modern JavaScript with module system

### Libraries & Dependencies
- **GSAP** (v3.9.1) - High-performance animation library
- **lil-gui** (v0.16.1) - Lightweight debug controls interface
- **canvas-sketch-util** (v1.10.0) - Utilities for creative coding
- **simple-input-events** (v2.0.0) - Cross-platform input handling

### Asset Pipeline
- **EXR Loader** - High Dynamic Range texture loading
- **PNG Textures** - Color and scale mapping textures
- **JSON Scene Data** - Particle path and animation data

## ✨ Key Features

### Visual Effects
- **32,768 Particles** - Massive particle system creating galaxy structure
- **Additive Blending** - Realistic glow and light accumulation effects
- **Depth-based Fog** - Atmospheric depth perception
- **Dynamic Scaling** - Particles scale based on distance and interaction
- **Color Mapping** - Texture-based particle coloring system

### Interactive Elements
- **Mouse/Touch Interaction** - Particles respond to cursor position via raycasting
- **Orbital Camera Controls** - 360° navigation around the galaxy
- **Real-time Animation** - Continuous particle movement and orbital mechanics
- **8 Orbiting Planets** - Dynamic celestial bodies with circular orbits
- **Responsive Design** - Adapts to different screen sizes and orientations

### Debug & Development
- **Live GUI Controls** - Real-time parameter adjustment
  - Progress slider (animation timeline)
  - Glow toggle (rendering mode)
  - Alpha controls (transparency)
  - Scale multipliers (particle sizing)

## 📁 Project Structure

```
blueyard-galaxy/
├── index.html                 # Entry point with minimal HTML structure
├── package.json              # Dependencies and build configuration
├── .parcelrc                 # Parcel bundler configuration
├── js/
│   ├── app.js                # Main application (408 lines)
│   ├── lib/                  # Third-party libraries (11 items)
│   └── shader/               # GLSL shader files
│       ├── fragment.glsl     # Particle fragment shader
│       ├── vertexParticles.glsl # Main particle vertex shader (378 lines)
│       ├── vertex.glsl       # Basic vertex shader
│       ├── vertexParticles1.glsl # Alternative vertex implementation
│       └── vertexParticles2.glsl # Another vertex variant
├── assets/
│   ├── ani-tiles.exr         # Particle position data (4.5MB HDR texture)
│   ├── color-tiles.png       # Particle color mapping (1.4MB)
│   ├── scale-texture.png     # Particle scale mapping (28KB)
│   └── scene.json           # Animation paths and biology data (101KB)
├── dist/                     # Built production files
└── docs/                     # Documentation (this directory)
```

## 🎮 Interactive Controls

### Mouse/Touch Interaction
- **Movement Detection** - Real-time cursor tracking
- **Raycasting** - 3D intersection detection with invisible plane
- **Particle Influence** - Cursor position affects nearby particles
- **Visual Feedback** - Black sphere indicator shows interaction point

### Camera Controls (OrbitControls)
- **Rotation** - Click and drag to orbit around galaxy center
- **Zoom** - Mouse wheel or pinch to zoom in/out
- **Pan** - Right-click drag or two-finger drag to pan view

### Debug GUI
- **Progress** (0-1) - Controls animation timeline
- **Glow** (boolean) - Toggles glow rendering mode
- **FD Alpha** (0-1) - Fade alpha transparency
- **Super Scale** (0-3) - Global particle scale multiplier

## 🔬 Technical Implementation

### Particle System Architecture
```javascript
// 32,768 particles with random positions
let particleCount = 32768;
let positions = new Float32Array(particleCount * 3);
let uvs = new Float32Array(particleCount * 2);

// Texture-based data lookup for particle properties
uniforms: {
    posTex: { value: exrTexture },      // Position data from EXR
    color: { value: colorTexture },     // Color mapping
    scaleTex: { value: scaleTexture },  // Scale mapping
    // ... additional uniforms
}
```

### Shader Pipeline
1. **Vertex Shader** - Processes each particle's position, scale, and color
2. **Fragment Shader** - Renders particle appearance with glow effects
3. **Uniform Updates** - Real-time parameter passing from JavaScript

### Animation Loop
```javascript
render() {
    // Update time-based animations
    this.time += 0.05;
    
    // Update planet positions (orbital mechanics)
    for (let i = 0; i < 8; i++) {
        let angle = Math.PI * 2 * i / 8 + this.time / 10;
        this.planets[i] = new THREE.Vector3(
            100 * Math.sin(angle),
            0,
            100 * Math.cos(angle)
        );
    }
    
    // Render with glow pass
    this.renderer.render(this.scene, this.camera);
}
```

## 🚀 Getting Started

### Prerequisites
- Node.js (v14+ recommended)
- Modern web browser with WebGL support
- Git for version control

### Installation
```bash
# Clone the repository
git clone https://github.com/Logrui/blueyard-galaxy.git
cd blueyard-galaxy

# Install dependencies
npm install

# Start development server
npx parcel index.html

# Build for production
npx parcel build index.html
```

### Development Workflow
1. **Local Development** - Parcel provides hot reload at `http://localhost:1234`
2. **Shader Editing** - GLSL files are automatically recompiled
3. **Asset Management** - Textures and JSON data are bundled automatically
4. **Production Build** - Optimized files generated in `dist/` directory

## 🎨 Customization Guide

### Modifying Particle Behavior
- **Count**: Change `Im = 32768` in `app.js` line 312
- **Distribution**: Modify position generation in lines 316-321
- **Colors**: Replace `color-tiles.png` texture
- **Scale**: Adjust `scale-texture.png` or uniform values

### Shader Customization
- **Fragment Shader**: Modify `fragment.glsl` for appearance changes
- **Vertex Shader**: Edit `vertexParticles.glsl` for position/animation logic
- **Uniforms**: Add new parameters in the material uniforms object

### Performance Optimization
- **Particle Count**: Reduce for better performance on mobile devices
- **Texture Resolution**: Lower resolution textures for faster loading
- **Render Quality**: Adjust `setPixelRatio` for performance vs quality balance

## 🔗 Repository Information

### Git Remotes
- **Your Fork**: `https://github.com/Logrui/blueyard-galaxy.git`
- **Original Source**: `https://github.com/anushkachauhxn/blueyard-galaxy.git`

### Recent Commits
- Latest updates focus on "blueyard" improvements
- Clean commit history with meaningful messages

## 🌟 Showcase Features

This project demonstrates mastery of:
- **Advanced WebGL Programming** - Custom shaders and rendering pipelines
- **3D Mathematics** - Vector operations, matrix transformations, orbital mechanics
- **Performance Optimization** - Efficient particle rendering at scale
- **Interactive Design** - Responsive user interface and controls
- **Modern Web Development** - ES6+ modules, build tools, asset management

## 📝 Notes

- **Browser Compatibility**: Requires WebGL-enabled browsers
- **Performance**: Optimized for desktop, may need adjustments for mobile
- **Asset Size**: Large texture files (4.5MB EXR) may affect load times
- **Extensibility**: Well-structured code allows for easy modifications and enhancements

---

*This project represents a high-quality example of creative coding and WebGL artistry, perfect for portfolios, educational purposes, or as a foundation for more complex 3D web experiences.*
