import React from 'react';

/** Shared photo treatment; image crops/reveals remain owned by the shot. */
export const EditorialMediaFrame:React.FC<{style:React.CSSProperties;children:React.ReactNode}>=({style,children})=>
  <div style={{position:'absolute',boxSizing:'border-box',padding:6,borderRadius:32,
    background:'#FFFEF9',border:'1px solid #142B3814',boxShadow:'0 12px 28px #142B3826',...style}}>
    <div style={{position:'relative',width:'100%',height:'100%',overflow:'hidden',borderRadius:25}}>
      {children}
    </div>
  </div>;
