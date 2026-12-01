// RiverDraw.jsx — draw rivers along real geometry, distinct colour per river,
// pin at every confluence. Generic: takes rivers.json (from prep_rivers.py).
// Drop into a Remotion src/ folder. Uses the same camera <g> transform as
// the map-zoom projects: parent passes x/y/scale already applied via a
// wrapping <g transform>. This component only draws inside that space.
//
// rivers.json shape:
// {
//   rivers: [{ id, name_en, name_ne, color, width, d, lengthPx,
//              source:{x,y,lon,lat}, mouth:{x,y,lon,lat},
//              drawStart, drawEnd,  // frames, from script timing
//              label:{x,y} }],
//   confluences: [{ id, name_ne, name_en, rivers:[a,b], x, y,
//                   frame, // frame the pin pops in
//                   labelDx, labelDy }]
// }
//
// Props: rivers, confluences, frame, scale (camera scale, for constant
// on-screen stroke width), activeId (optional: river to highlight;
// others dim to 0.25), labelScale (optional font scaling).
import React from "react";
import { interpolate, spring, useVideoConfig } from "remotion";

export const RiverDraw = ({
  rivers,
  confluences = [],
  frame,
  scale = 1,
  activeId = null,
  labelScale = 1,
}) => {
  const { fps } = useVideoConfig();

  return (
    <g>
      {rivers.map((r) => {
        const draw = interpolate(frame, [r.drawStart, r.drawEnd], [0, 1], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        });
        const dimmed = activeId && r.id !== activeId;
        const w = r.width / scale;
        const glowW = w * 2.2;
        const showLabel = frame >= r.drawEnd - 6;
        return (
          <g key={r.id} opacity={dimmed ? 0.25 : 1}>
            {/* glow underlay */}
            <path
              d={r.d}
              fill="none"
              stroke={r.color}
              strokeWidth={glowW}
              strokeLinecap="round"
              strokeLinejoin="round"
              opacity={0.35}
              strokeDasharray={r.lengthPx}
              strokeDashoffset={interpolate(draw, [0, 1], [r.lengthPx, 0])}
            />
            {/* main stroke, draws upstream -> downstream */}
            <path
              d={r.d}
              fill="none"
              stroke={r.color}
              strokeWidth={w}
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeDasharray={r.lengthPx}
              strokeDashoffset={interpolate(draw, [0, 1], [r.lengthPx, 0])}
            />
            {/* source dot */}
            <circle
              cx={r.source.x}
              cy={r.source.y}
              r={10 / scale}
              fill={r.color}
              stroke="#fff"
              strokeWidth={3 / scale}
              opacity={interpolate(frame, [r.drawStart, r.drawStart + 10], [0, 1], {
                extrapolateLeft: "clamp",
                extrapolateRight: "clamp",
              })}
            />
            {/* river name label once fully drawn */}
            {showLabel && r.label && (
              <text
                x={r.label.x}
                y={r.label.y}
                fontSize={34 / scale}
                fontWeight={700}
                fill="#fff"
                stroke="#000"
                strokeWidth={6 / scale}
                paintOrder="stroke"
                textAnchor="middle"
                opacity={interpolate(frame, [r.drawEnd - 6, r.drawEnd + 10], [0, 1], {
                  extrapolateLeft: "clamp",
                  extrapolateRight: "clamp",
                })}
              >
                {r.name_ne || r.name_en}
              </text>
            )}
          </g>
        );
      })}

      {confluences.map((c) => {
        const pop = spring({
          frame: frame - c.frame,
          fps,
          config: { damping: 12, stiffness: 180 },
        });
        const visible = frame >= c.frame;
        if (!visible) return null;
        const pulse = interpolate(frame, [c.frame, c.frame + 40], [1, 1.9], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        });
        const pulseOp = interpolate(frame, [c.frame, c.frame + 40], [0.8, 0], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        });
        const pinS = 1 / scale;
        return (
          <g key={c.id} transform={`translate(${c.x}, ${c.y}) scale(${pop * pinS})`}>
            {/* pulsing ring */}
            <circle r={34 * pulse} fill="none" stroke="#fff" strokeWidth={5} opacity={pulseOp} />
            <circle r={34} fill="none" stroke="#fff" strokeWidth={4} opacity={0.5} />
            {/* pin */}
            <path
              d="M0,10 C -22,-14 -22,-44 0,-44 C 22,-44 22,-14 0,10 Z"
              fill="#EF4444"
              stroke="#fff"
              strokeWidth={4}
              transform="translate(0,-6)"
            />
            <circle cx={0} cy={-26} r={9} fill="#fff" />
            {/* confluence label */}
            <text
              x={(c.labelDx || 0) * scale}
              y={(c.labelDy || -70) * scale}
              fontSize={36 * labelScale}
              fontWeight={800}
              fill="#FDE68A"
              stroke="#000"
              strokeWidth={7}
              paintOrder="stroke"
              textAnchor="middle"
            >
              {c.name_ne || c.name_en}
            </text>
          </g>
        );
      })}
    </g>
  );
};
