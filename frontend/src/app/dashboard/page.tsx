'use client';

import { useState, useEffect, useMemo } from 'react';
import { useAuth, UserButton } from '@clerk/nextjs';
import Link from 'next/link';
import { apiFetch } from '@/lib/api';
import Timeline, { TimelineEvent } from '@/components/Timeline';
import { 
  AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
  PieChart, Pie, Cell, Legend
} from 'recharts';
import { 
  Flame, Monitor, Shuffle, Timer, Sliders, Calendar, Sparkles, AlertTriangle, RefreshCw
} from 'lucide-react';

// Sample mock data for local testing fallback if API backend is empty or unreachable
const fallbackEvents: TimelineEvent[] = [
  {
    id: 'e1',
    timestamp: new Date(Date.now() - 3.5 * 3600 * 1000).toISOString(),
    duration: 3600,
    data: { app: 'Code', title: 'services.py - LifeLens' },
    bucket_hostname: 'work-laptop',
    bucket_type: 'window'
  },
  {
    id: 'e2',
    timestamp: new Date(Date.now() - 2.5 * 3600 * 1000).toISOString(),
    duration: 1800,
    data: { app: 'chrome', title: 'Google Search: Neon databases documentation' },
    bucket_hostname: 'work-laptop',
    bucket_type: 'window'
  },
  {
    id: 'e3',
    timestamp: new Date(Date.now() - 2.0 * 3600 * 1000).toISOString(),
    duration: 1200,
    data: { app: 'Slack', title: '#general channel - LifeLens workspace' },
    bucket_hostname: 'work-laptop',
    bucket_type: 'window'
  },
  {
    id: 'e4',
    timestamp: new Date(Date.now() - 1.5 * 3600 * 1000).toISOString(),
    duration: 4800,
    data: { app: 'Code', title: 'Timeline.tsx - LifeLens frontend' },
    bucket_hostname: 'work-laptop',
    bucket_type: 'window'
  },
  {
    id: 'e5',
    timestamp: new Date(Date.now() - 0.5 * 3600 * 1000).toISOString(),
    duration: 1800,
    data: { app: 'spotify', title: 'Lofi Beats Playlist' },
    bucket_hostname: 'work-laptop',
    bucket_type: 'window'
  }
];

const fallbackTrends = [
  { date: 'Mon', focusTime: 4.2 },
  { date: 'Tue', focusTime: 5.8 },
  { date: 'Wed', focusTime: 3.5 },
  { date: 'Thu', focusTime: 6.2 },
  { date: 'Fri', focusTime: 5.0 },
  { date: 'Sat', focusTime: 2.1 },
  { date: 'Sun', focusTime: 4.8 },
];

const fallbackDistribution = [
  { name: 'Coding & Dev', value: 65, color: '#6366f1' },
  { name: 'Research & Search', value: 20, color: '#f59e0b' },
  { name: 'Communication', value: 10, color: '#10b981' },
  { name: 'Others', value: 5, color: '#64748b' }
];

export default function Dashboard() {
  const { getToken } = useAuth();
  const [mounted, setMounted] = useState(false);
  const [events, setEvents] = useState<TimelineEvent[]>([]);
  const [loading, setLoading] = useState(true);
  const [isFallback, setIsFallback] = useState(false);

  // Timer states for Pomodoro Widget
  const [timerSeconds, setTimerSeconds] = useState(1500); // 25 min default
  const [timerActive, setTimerActive] = useState(false);

  useEffect(() => {
    setMounted(true);
    fetchTelemetry();
  }, []);

  // Pomodoro countdown timer logic
  useEffect(() => {
    let interval: any = null;
    if (timerActive && timerSeconds > 0) {
      interval = setInterval(() => {
        setTimerSeconds(s => s - 1);
      }, 1000);
    } else if (timerSeconds === 0) {
      setTimerActive(false);
      alert('Focus session completed! Take a short break.');
    }
    return () => clearInterval(interval);
  }, [timerActive, timerSeconds]);

  const fetchTelemetry = async () => {
    setLoading(true);
    try {
      // In a real configuration, we'd fetch dashboard telemetry from: /api/v1/analytics/timeline/
      // For this phase, we make a fetch or fall back to mock data if empty.
      const res = await apiFetch('/api/v1/sync/events/', {}, getToken);
      if (res.ok) {
        // If data exists, use it. Otherwise trigger fallbacks.
        const data = await res.json();
        if (Array.isArray(data) && data.length > 0) {
          setEvents(data);
          setIsFallback(false);
        } else {
          setEvents(fallbackEvents);
          setIsFallback(true);
        }
      } else {
        setEvents(fallbackEvents);
        setIsFallback(true);
      }
    } catch (e) {
      setEvents(fallbackEvents);
      setIsFallback(true);
    } finally {
      setLoading(false);
    }
  };

  const handleResetTimer = () => {
    setTimerActive(false);
    setTimerSeconds(1500);
  };

  const formatTimer = (seconds: number) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
  };

  // Generate simple data grid for the Github-style Focus Score Heatmap (15 columns x 7 rows)
  const heatmapData = useMemo(() => {
    const grid = [];
    const scores = [80, 92, 45, 0, 75, 88, 90, 60, 30, 95, 82, 100, 0, 85, 90];
    for (let c = 0; c < 15; c++) {
      const col = [];
      for (let r = 0; r < 7; r++) {
        // distribute scores pseudo-randomly
        const scoreIdx = (c + r) % scores.length;
        col.push(scores[scoreIdx]);
      }
      grid.push(col);
    }
    return grid;
  }, []);

  if (!mounted) return null;

  return (
    <div className="flex-1 min-h-screen bg-background text-foreground flex flex-col">
      
      {/* Navbar */}
      <header className="border-b border-white/5 bg-slate-950/40 backdrop-blur-md sticky top-0 z-30 px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
        <div className="flex items-center space-x-3">
          <div className="w-8 h-8 rounded-lg bg-gradient-to-tr from-blue-600 to-indigo-600 flex items-center justify-center font-bold text-white shadow-lg shadow-blue-500/20">
            L
          </div>
          <span className="font-extrabold text-lg text-white tracking-wider glow-text-blue">
            LifeLens
          </span>
        </div>

        <div className="flex items-center space-x-6">
          <Link 
            href="/dashboard/settings" 
            className="text-sm font-medium text-slate-400 hover:text-white transition-colors flex items-center gap-1.5"
          >
            <Sliders className="w-4 h-4" /> Settings
          </Link>
          <UserButton />
        </div>
      </header>

      {/* Main Workspace Layout */}
      <main className="flex-1 max-w-7xl w-full mx-auto p-4 sm:p-6 lg:p-8 space-y-8">

        {/* Dashboard Title & Notices */}
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div>
            <h1 className="text-3xl font-extrabold tracking-tight text-white flex items-center gap-2">
              Welcome Back <Sparkles className="w-6 h-6 text-yellow-400 animate-pulse" />
            </h1>
            <p className="text-slate-400 text-sm mt-1">
              Here is your focus overview and real-time dashboard telemetry.
            </p>
          </div>

          <div className="flex items-center gap-3">
            {isFallback && (
              <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/20">
                <AlertTriangle className="w-3.5 h-3.5" /> Static Preview Mode
              </span>
            )}
            <button 
              onClick={fetchTelemetry}
              className="px-3.5 py-1.5 rounded-lg border border-white/5 bg-slate-950/40 text-slate-400 hover:text-white transition-colors flex items-center gap-1.5 text-xs font-medium cursor-pointer"
            >
              <RefreshCw className="w-3 h-3" /> Refresh
            </button>
          </div>
        </div>

        {/* Top Analytics Cards Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          
          {/* Card 1: Focus Score */}
          <div className="glass-card glass-card-hover p-6 rounded-xl border border-white/5 shadow-xl flex items-center space-x-4">
            <div className="p-3 rounded-lg bg-indigo-500/10 text-indigo-400">
              <Flame className="w-6 h-6" />
            </div>
            <div>
              <p className="text-xs text-slate-400 font-semibold uppercase tracking-wider">Focus Score</p>
              <p className="text-2xl font-black text-white mt-1">84%</p>
            </div>
          </div>

          {/* Card 2: Screen Time */}
          <div className="glass-card glass-card-hover p-6 rounded-xl border border-white/5 shadow-xl flex items-center space-x-4">
            <div className="p-3 rounded-lg bg-blue-500/10 text-blue-400">
              <Monitor className="w-6 h-6" />
            </div>
            <div>
              <p className="text-xs text-slate-400 font-semibold uppercase tracking-wider">Screen Time</p>
              <p className="text-2xl font-black text-white mt-1">7.5 Hrs</p>
            </div>
          </div>

          {/* Card 3: Context Switches */}
          <div className="glass-card glass-card-hover p-6 rounded-xl border border-white/5 shadow-xl flex items-center space-x-4">
            <div className="p-3 rounded-lg bg-emerald-500/10 text-emerald-400">
              <Shuffle className="w-6 h-6" />
            </div>
            <div>
              <p className="text-xs text-slate-400 font-semibold uppercase tracking-wider">Context Switches</p>
              <p className="text-2xl font-black text-white mt-1">42</p>
            </div>
          </div>

          {/* Card 4: Focus session Pomodoro */}
          <div className="glass-card glass-card-hover p-6 rounded-xl border border-white/5 shadow-xl flex items-center justify-between">
            <div className="flex items-center space-x-4">
              <div className="p-3 rounded-lg bg-red-500/10 text-red-400">
                <Timer className="w-6 h-6 animate-pulse" />
              </div>
              <div>
                <p className="text-xs text-slate-400 font-semibold uppercase tracking-wider">Focus Timer</p>
                <p className="text-2xl font-black text-white font-mono mt-1">{formatTimer(timerSeconds)}</p>
              </div>
            </div>
            <button 
              onClick={() => setTimerActive(!timerActive)}
              className="px-3 py-1 rounded-md text-xs font-semibold bg-white text-slate-950 hover:bg-slate-200 transition-colors"
            >
              {timerActive ? 'Pause' : 'Start'}
            </button>
          </div>

        </div>

        {/* Dynamic Gantt Timeline Widget */}
        <Timeline events={events} />

        {/* Recharts Data Visualization Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          
          {/* Chart Left: Focus Trends Area Chart */}
          <div className="glass-card p-6 rounded-xl border border-white/5 shadow-xl space-y-4">
            <h2 className="text-base font-bold text-white flex items-center gap-2">
              Focus Time Trends (Last 7 Days)
            </h2>
            <div className="h-72 w-full">
              <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={fallbackTrends} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
                  <defs>
                    <linearGradient id="colorFocus" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="5%" stopColor="#6366f1" stopOpacity={0.4}/>
                      <stop offset="95%" stopColor="#6366f1" stopOpacity={0.0}/>
                    </linearGradient>
                  </defs>
                  <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.02)" />
                  <XAxis dataKey="date" stroke="#94a3b8" fontSize={11} tickLine={false} />
                  <YAxis stroke="#94a3b8" fontSize={11} tickLine={false} unit="h" />
                  <Tooltip 
                    contentStyle={{ backgroundColor: '#0f172a', borderColor: 'rgba(255,255,255,0.1)', borderRadius: '8px' }}
                    labelStyle={{ color: '#94a3b8', fontWeight: 'bold' }}
                    itemStyle={{ color: '#fff' }}
                  />
                  <Area type="monotone" dataKey="focusTime" stroke="#6366f1" strokeWidth={2.5} fillOpacity={1} fill="url(#colorFocus)" />
                </AreaChart>
              </ResponsiveContainer>
            </div>
          </div>

          {/* Chart Right: App Category Donut Chart */}
          <div className="glass-card p-6 rounded-xl border border-white/5 shadow-xl space-y-4">
            <h2 className="text-base font-bold text-white flex items-center gap-2">
              Focus Distribution
            </h2>
            <div className="h-72 w-full flex flex-col sm:flex-row items-center justify-center">
              <div className="h-full w-full sm:w-1/2">
                <ResponsiveContainer width="100%" height="100%">
                  <PieChart>
                    <Pie
                      data={fallbackDistribution}
                      cx="50%"
                      cy="50%"
                      innerRadius={60}
                      outerRadius={80}
                      paddingAngle={4}
                      dataKey="value"
                    >
                      {fallbackDistribution.map((entry, index) => (
                        <Cell key={`cell-${index}`} fill={entry.color} />
                      ))}
                    </Pie>
                    <Tooltip 
                      contentStyle={{ backgroundColor: '#0f172a', borderColor: 'rgba(255,255,255,0.1)', borderRadius: '8px' }}
                      itemStyle={{ color: '#fff' }}
                    />
                  </PieChart>
                </ResponsiveContainer>
              </div>

              {/* Custom Legend */}
              <div className="space-y-3 sm:w-1/2 mt-4 sm:mt-0">
                {fallbackDistribution.map((item, index) => (
                  <div key={item.name} className="flex items-center space-x-3 text-xs">
                    <span className="w-3.5 h-3.5 rounded-full flex-shrink-0" style={{ backgroundColor: item.color }}></span>
                    <span className="font-medium text-slate-300">{item.name}</span>
                    <span className="text-slate-500 font-bold ml-auto">{item.value}%</span>
                  </div>
                ))}
              </div>
            </div>
          </div>

        </div>

        {/* GitHub-style Heatmap Grid */}
        <div className="glass-card p-6 rounded-xl border border-white/5 shadow-xl space-y-4">
          <div className="flex items-center justify-between">
            <h2 className="text-base font-bold text-white flex items-center gap-2">
              <Calendar className="w-5 h-5 text-indigo-400" /> Focus Grid Calendar
            </h2>
            <span className="text-xs text-slate-500 font-medium">Daily productivity scoring heatmap</span>
          </div>

          <div className="overflow-x-auto pb-2">
            <div className="flex gap-[4px] min-w-max">
              {heatmapData.map((col, colIdx) => (
                <div key={`col-${colIdx}`} className="flex flex-col gap-[4px]">
                  {col.map((score, rowIdx) => {
                    // map focus score to heat levels
                    let color = 'bg-slate-900 border-white/[0.01]';
                    if (score > 90) color = 'bg-indigo-500 border-indigo-400/10 shadow-[0_0_8px_rgba(99,102,241,0.2)]';
                    else if (score > 75) color = 'bg-indigo-700 border-indigo-600/10';
                    else if (score > 50) color = 'bg-indigo-900/60 border-indigo-900/10';
                    else if (score > 0) color = 'bg-indigo-950 border-indigo-950/20';

                    return (
                      <div 
                        key={`cell-${colIdx}-${rowIdx}`}
                        className={`w-[13px] h-[13px] rounded-[2px] border ${color} transition-all duration-300 hover:scale-125 cursor-pointer`}
                        title={`Focus Score: ${score}%`}
                      />
                    );
                  })}
                </div>
              ))}
            </div>
          </div>

          <div className="flex items-center gap-2 text-[10px] text-slate-500 justify-end">
            <span>Less Focus</span>
            <div className="flex gap-[3px]">
              <div className="w-[10px] h-[10px] rounded-[1px] bg-slate-900 border border-white/5"></div>
              <div className="w-[10px] h-[10px] rounded-[1px] bg-indigo-950"></div>
              <div className="w-[10px] h-[10px] rounded-[1px] bg-indigo-900/60"></div>
              <div className="w-[10px] h-[10px] rounded-[1px] bg-indigo-700"></div>
              <div className="w-[10px] h-[10px] rounded-[1px] bg-indigo-500"></div>
            </div>
            <span>More Focus</span>
          </div>
        </div>

      </main>

      {/* Footer */}
      <footer className="border-t border-white/5 bg-slate-950/10 py-6 text-center text-xs text-slate-500">
        &copy; {new Date().getFullYear()} LifeLens. Privacy-first, open-source personal executive timeline.
      </footer>

    </div>
  );
}
