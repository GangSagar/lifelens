'use client';

import React, { useState, useMemo } from 'react';
import { ZoomIn, ZoomOut, Clock, Layers, Laptop, AlertCircle } from 'lucide-react';

export interface TimelineEvent {
  id: string;
  timestamp: string; // ISO 8601 string
  duration: number; // in seconds
  data: {
    app?: string;
    title?: string;
    category?: string;
    [key: string]: any;
  };
  bucket_client_id?: string;
  bucket_hostname?: string;
  bucket_type?: string;
}

interface TimelineProps {
  events: TimelineEvent[];
  startTime?: string;
  endTime?: string;
}

export default function Timeline({ events, startTime: propStartTime, endTime: propEndTime }: TimelineProps) {
  const [zoomRange, setZoomRange] = useState<'1h' | '3h' | '24h'>('24h');
  const [hoveredEvent, setHoveredEvent] = useState<TimelineEvent | null>(null);
  const [tooltipPos, setTooltipPos] = useState<{ x: number; y: number }>({ x: 0, y: 0 });

  // 1. Determine timeline window bounds
  const bounds = useMemo(() => {
    if (events.length === 0) {
      const now = new Date();
      return {
        start: new Date(now.getTime() - 24 * 3600 * 1000),
        end: now,
      };
    }

    const eventTimes = events.map(e => new Date(e.timestamp).getTime());
    const minTime = propStartTime ? new Date(propStartTime).getTime() : Math.min(...eventTimes);
    const maxTime = propEndTime ? new Date(propEndTime).getTime() : Math.max(...eventTimes);

    // Apply zoom range selection from maximum time backwards
    let start = minTime;
    const end = maxTime;
    
    if (zoomRange === '1h') {
      start = end - 1 * 3600 * 1000;
    } else if (zoomRange === '3h') {
      start = end - 3 * 3600 * 1000;
    } else {
      start = end - 24 * 3600 * 1000;
    }

    return {
      start: new Date(Math.max(start, minTime)),
      end: new Date(end),
    };
  }, [events, zoomRange, propStartTime, propEndTime]);

  // 2. Group events into lanes (by hostname and bucket type)
  const lanes = useMemo(() => {
    const grouped: { [key: string]: TimelineEvent[] } = {};
    
    events.forEach(event => {
      const host = event.bucket_hostname || 'unknown-device';
      const type = event.bucket_type || 'window';
      const key = `${host} (${type})`;
      
      const evtTime = new Date(event.timestamp).getTime();
      // Only include events that overlap the active viewport bounds
      const evtEnd = evtTime + (event.duration * 1000);
      if (evtEnd >= bounds.start.getTime() && evtTime <= bounds.end.getTime()) {
        if (!grouped[key]) {
          grouped[key] = [];
        }
        grouped[key].push(event);
      }
    });

    return Object.entries(grouped).map(([name, items]) => ({
      name,
      events: items,
    }));
  }, [events, bounds]);

  // 3. Priority Mapping helper for Primary merged lane
  const getEventPriority = (event: TimelineEvent) => {
    const app = (event.data.app || '').toLowerCase();
    const title = (event.data.title || '').toLowerCase();

    // 1. Coding / IDE interactions (High priority)
    if (
      app.includes('code') || 
      app.includes('cursor') || 
      app.includes('terminal') || 
      app.includes('iterm') ||
      title.includes('.py') ||
      title.includes('.ts') ||
      title.includes('github')
    ) {
      return { priority: 4, label: 'Coding', color: 'bg-indigo-600 border-indigo-400', zIndex: 'z-40' };
    }
    
    // 2. Communication Apps
    if (
      app.includes('slack') || 
      app.includes('discord') || 
      app.includes('teams') || 
      app.includes('whatsapp')
    ) {
      return { priority: 3, label: 'Communication', color: 'bg-emerald-600 border-emerald-400', zIndex: 'z-30' };
    }

    // 3. Browsers / Research
    if (
      app.includes('chrome') || 
      app.includes('firefox') || 
      app.includes('safari') || 
      app.includes('edge')
    ) {
      return { priority: 2, label: 'Research', color: 'bg-amber-600 border-amber-400', zIndex: 'z-20' };
    }

    // 4. Idle / Other (Low priority)
    return { priority: 1, label: 'Idle / Active', color: 'bg-slate-600 border-slate-500', zIndex: 'z-10' };
  };

  // Helper to map event bounds to percentage styles
  const getEventStyle = (event: TimelineEvent, boundsStart: number, boundsEnd: number) => {
    const eventStart = new Date(event.timestamp).getTime();
    const eventEnd = eventStart + (event.duration * 1000);
    const viewportDuration = boundsEnd - boundsStart;

    const startPercent = Math.max(0, ((eventStart - boundsStart) / viewportDuration) * 100);
    const endPercent = Math.min(100, ((eventEnd - boundsStart) / viewportDuration) * 100);
    const widthPercent = Math.max(0.5, endPercent - startPercent); // min 0.5% width for visibility

    const meta = getEventPriority(event);

    return {
      left: `${startPercent}%`,
      width: `${widthPercent}%`,
      colorClass: meta.color,
      zIndexClass: meta.zIndex,
    };
  };

  const handleMouseMove = (e: React.MouseEvent, event: TimelineEvent) => {
    const rect = e.currentTarget.getBoundingClientRect();
    // Position relative to screen viewport
    setTooltipPos({
      x: e.clientX + 10,
      y: e.clientY + 10
    });
    setHoveredEvent(event);
  };

  return (
    <div className="space-y-6 w-full text-white">
      {/* Zoom / Presets Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 bg-slate-950/40 p-4 rounded-xl border border-white/5">
        <div className="flex items-center space-x-3">
          <Clock className="w-5 h-5 text-blue-400" />
          <div>
            <h3 className="font-semibold text-white">Interactive Gantt Timeline</h3>
            <p className="text-xs text-muted-foreground">
              {bounds.start.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })} – {bounds.end.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })} ({bounds.start.toLocaleDateString()})
            </p>
          </div>
        </div>

        {/* Viewport Zoom Controller */}
        <div className="flex items-center bg-slate-900 rounded-lg p-1 border border-white/5 text-sm">
          {(['1h', '3h', '24h'] as const).map((range) => (
            <button
              key={range}
              onClick={() => setZoomRange(range)}
              className={`px-3 py-1 rounded-md font-medium transition-all ${
                zoomRange === range
                  ? 'bg-white text-slate-950 shadow-md'
                  : 'text-slate-400 hover:text-white'
              }`}
            >
              {range === '1h' ? '1 Hour' : range === '3h' ? '3 Hours' : '24 Hours'}
            </button>
          ))}
        </div>
      </div>

      {events.length === 0 ? (
        <div className="p-12 text-center rounded-xl border border-dashed border-white/10 text-muted-foreground text-sm flex flex-col items-center gap-2">
          <AlertCircle className="w-8 h-8 text-slate-500" />
          No event logs recorded within the selected viewport. Ensure watchers are active.
        </div>
      ) : (
        <div className="glass-card rounded-xl border border-white/5 p-6 space-y-8 overflow-hidden shadow-2xl relative">
          
          {/* Timeline Grid Background Ruler */}
          <div className="absolute inset-x-6 top-16 bottom-6 flex justify-between pointer-events-none opacity-[0.02] border-x border-white">
            <div className="border-r border-white w-0 h-full"></div>
            <div className="border-r border-white w-0 h-full"></div>
            <div className="border-r border-white w-0 h-full"></div>
            <div className="border-r border-white w-0 h-full"></div>
          </div>

          {/* 1. Primary Unified Merged Lane */}
          <div className="space-y-2">
            <div className="flex items-center space-x-2 text-sm font-semibold text-blue-400">
              <Layers className="w-4 h-4" />
              <span>Primary Consolidated Timeline</span>
            </div>
            <div className="relative h-8 w-full bg-slate-950/60 rounded-lg overflow-hidden border border-white/5">
              {events.map((event) => {
                const style = getEventStyle(event, bounds.start.getTime(), bounds.end.getTime());
                return (
                  <div
                    key={`primary-${event.id}`}
                    className={`absolute top-0 bottom-0 border-r border-white/10 opacity-90 cursor-help transition-opacity duration-150 hover:opacity-100 ${style.colorClass} ${style.zIndexClass}`}
                    style={{ left: style.left, width: style.width }}
                    onMouseMove={(e) => handleMouseMove(e, event)}
                    onMouseLeave={() => setHoveredEvent(null)}
                  />
                );
              })}
            </div>
          </div>

          {/* Divider */}
          <div className="border-t border-white/5"></div>

          {/* 2. Segregated Hostname Row Lanes */}
          <div className="space-y-4">
            <div className="flex items-center space-x-2 text-sm font-semibold text-slate-400">
              <Laptop className="w-4 h-4" />
              <span>Source Device Lanes</span>
            </div>
            <div className="space-y-3">
              {lanes.map((lane) => (
                <div key={lane.name} className="flex flex-col sm:flex-row sm:items-center gap-2">
                  {/* Lane Title */}
                  <span className="w-40 text-xs text-slate-400 font-mono truncate select-all" title={lane.name}>
                    {lane.name}
                  </span>
                  
                  {/* Lane Row viewport */}
                  <div className="flex-1 relative h-6 bg-slate-950/40 rounded-md overflow-hidden border border-white/5">
                    {lane.events.map((event) => {
                      const style = getEventStyle(event, bounds.start.getTime(), bounds.end.getTime());
                      return (
                        <div
                          key={`lane-${event.id}`}
                          className={`absolute top-0 bottom-0 border-r border-white/10 opacity-70 cursor-help hover:opacity-100 hover:scale-y-105 transition-all ${style.colorClass}`}
                          style={{ left: style.left, width: style.width }}
                          onMouseMove={(e) => handleMouseMove(e, event)}
                          onMouseLeave={() => setHoveredEvent(null)}
                        />
                      );
                    })}
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Legend */}
          <div className="flex flex-wrap items-center gap-6 text-xs text-slate-400 pt-2">
            <div className="flex items-center gap-2">
              <span className="w-3 h-3 rounded bg-indigo-600"></span> Coding & Development
            </div>
            <div className="flex items-center gap-2">
              <span className="w-3 h-3 rounded bg-emerald-600"></span> Communication
            </div>
            <div className="flex items-center gap-2">
              <span className="w-3 h-3 rounded bg-amber-600"></span> Web Browsing
            </div>
            <div className="flex items-center gap-2">
              <span className="w-3 h-3 rounded bg-slate-600"></span> Idle / General
            </div>
          </div>

        </div>
      )}

      {/* Floating Detailed Hover Tooltip */}
      {hoveredEvent && (
        <div
          className="fixed z-50 glass-card p-3 rounded-lg border border-white/10 shadow-2xl text-xs space-y-2 pointer-events-none max-w-sm"
          style={{ left: tooltipPos.x, top: tooltipPos.y }}
        >
          <div className="flex items-center justify-between font-semibold text-white gap-4 border-b border-white/5 pb-1">
            <span className="text-blue-400 font-mono">
              {hoveredEvent.data.app || 'General Activity'}
            </span>
            <span className="text-slate-400 font-mono text-[10px]">
              {(hoveredEvent.duration).toFixed(1)}s
            </span>
          </div>
          {hoveredEvent.data.title && (
            <p className="text-white break-words select-all leading-relaxed font-sans">
              {hoveredEvent.data.title}
            </p>
          )}
          <div className="flex justify-between items-center text-[10px] text-slate-400 pt-1">
            <span>
              {new Date(hoveredEvent.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' })}
            </span>
            <span className="font-mono opacity-80">
              {hoveredEvent.bucket_hostname || 'local'}
            </span>
          </div>
        </div>
      )}
    </div>
  );
}
