import React, { useRef } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import * as THREE from 'three';

function FloatingShape({ position, color, size, speed }) {
  const ref = useRef();
  
  useFrame((state) => {
    const t = state.clock.getElapsedTime();
    ref.current.position.y = position[1] + Math.sin(t * speed) * 0.5;
    ref.current.position.x = position[0] + Math.cos(t * speed * 0.5) * 0.5;
    ref.current.rotation.x += 0.01;
    ref.current.rotation.y += 0.01;
  });

  return (
    <mesh ref={ref} position={position}>
      <sphereGeometry args={[size, 32, 32]} />
      <meshStandardMaterial 
        color={color} 
        roughness={0.1} 
        metalness={0.8} 
        emissive={color} 
        emissiveIntensity={0.2} 
      />
    </mesh>
  );
}

export default function ThreeBackground() {
  return (
    <div className="fixed inset-0 -z-10 h-full w-full bg-slate-950">
      <Canvas camera={{ position: [0, 0, 5], fov: 75 }}>
        <ambientLight intensity={0.5} />
        <pointLight position={[10, 10, 10]} intensity={1} />
        <spotLight position={[-10, 10, 10]} angle={0.15} penumbra={1} intensity={1} />
        
        {/* Abstract floating elements to look "attractive" and modern */}
        <FloatingShape position={[-2, 1, -2]} color="#3b82f6" size={0.8} speed={0.5} />
        <FloatingShape position={[2, -1, -1]} color="#8b5cf6" size={1.2} speed={0.7} />
        <FloatingShape position={[-1, -2, -3]} color="#06b6d4" size={0.6} speed={0.4} />
        <FloatingShape position={[3, 2, -4]} color="#6366f1" size={0.9} speed={0.6} />
        
        {/* Background grid-like particle feel */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -2, 0]}>
          <planeGeometry args={[20, 20]} />
          <meshStandardMaterial color="#1e293b" wireframe />
        </mesh>
      </Canvas>
    </div>
  );
}
