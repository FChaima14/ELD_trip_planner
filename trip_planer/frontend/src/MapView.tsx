import React, { useEffect, useRef } from 'react'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'


export default function MapView({ geometry} : any) {
    const ref = useRef(null)
    useEffect(() => {
        if (!ref.current) return
        const map = L.map(ref.current)
        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
            attribution: '&copy; OpenStreetMap contributors'
        }).addTo(map)


        if (geometry) {
            const coords = geometry.coordinates.map(([lon, lat]) => [lat, lon])
            const line = L.polyline(coords).addTo(map)
            map.fitBounds(line.getBounds(), { padding: [20, 20] })
        } else {
            map.setView([39.5, -98.35], 4)
        }


        return () => map.remove()
    }, [geometry])


    return <div style={{
        height: '360px', borderRadius: '12px', overflow: 'hidden'
    }} ref={ref}></div>
}