import React from 'react'


export default function LogGallery({ days } : any){
return (
<div className="gallery">
{days.map((d, i) => (
<div key={i}>
<div className="small" style={{marginBottom:6}}>{d.date}</div>
<img className="log" src={`data:image/png;base64,${d.log_image_base64}`} alt={`ELD ${d.date}`} />
</div>
))}
</div>
)
}