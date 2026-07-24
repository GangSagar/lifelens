import Link from 'next/link';
import { Sparkles, Shield, Zap, Layout } from 'lucide-react';

export default function Home() {
  return (
    <div className="flex-1 min-h-screen bg-slate-950 text-slate-100 flex flex-col justify-between selection:bg-indigo-500 selection:text-white">
      
      {/* Grid Overlay */}
      <div className="absolute inset-0 bg-[linear-gradient(to_right,#0f172a_1px,transparent_1px),linear-gradient(to_bottom,#0f172a_1px,transparent_1px)] bg-[size:4rem_4rem] [mask-image:radial-gradient(ellipse_60%_50%_at_50%_0%,#000_70%,transparent_100%)] pointer-events-none" />

      {/* Navbar */}
      <header className="max-w-7xl w-full mx-auto px-6 h-20 flex items-center justify-between relative z-10">
        <div className="flex items-center space-x-3">
          <div className="w-8 h-8 rounded-lg bg-gradient-to-tr from-blue-600 to-indigo-600 flex items-center justify-center font-bold text-white shadow-lg shadow-blue-500/20">
            L
          </div>
          <span className="font-extrabold text-lg text-white tracking-wider">
            LifeLens
          </span>
        </div>
        <Link 
          href="/dashboard" 
          className="px-4 py-2 rounded-lg bg-white text-slate-950 font-semibold hover:bg-slate-200 transition-colors shadow-lg shadow-white/5"
        >
          Dashboard
        </Link>
      </header>

      {/* Hero Section */}
      <main className="max-w-4xl w-full mx-auto px-6 py-20 text-center space-y-8 relative z-10 my-auto">
        <div className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/20 shadow-[0_0_15px_rgba(99,102,241,0.1)]">
          <Sparkles className="w-3.5 h-3.5" /> Introducing LifeLens Personal Analytics
        </div>
        
        <h1 className="text-5xl sm:text-6xl font-black tracking-tight text-white leading-[1.15]">
          Your Life's <span className="bg-clip-text text-transparent bg-gradient-to-r from-blue-400 via-indigo-400 to-emerald-400">Executive Dashboard</span>
        </h1>
        
        <p className="max-w-2xl mx-auto text-slate-400 text-lg sm:text-xl font-medium leading-relaxed">
          A premium, privacy-first, self-hostable personal timeline. Track your screen focus states, context switches, and IDE metrics with absolute privacy.
        </p>

        <div className="flex flex-col sm:flex-row items-center justify-center gap-4 pt-4">
          <Link
            href="/dashboard"
            className="w-full sm:w-auto px-8 py-3 rounded-lg bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white font-bold transition-all shadow-xl shadow-indigo-600/20 hover:scale-105"
          >
            Access Dashboard
          </Link>
          <a
            href="https://github.com"
            target="_blank"
            className="w-full sm:w-auto px-8 py-3 rounded-lg bg-slate-900 border border-slate-800 hover:border-slate-700 text-slate-300 font-semibold hover:text-white transition-all hover:scale-105"
          >
            Documentation
          </a>
        </div>

        {/* Feature Highlights Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-6 pt-16 text-left">
          
          <div className="p-6 rounded-xl bg-slate-900/40 border border-slate-900 shadow-lg space-y-3">
            <div className="w-10 h-10 rounded-lg bg-indigo-500/10 text-indigo-400 flex items-center justify-center">
              <Shield className="w-5 h-5" />
            </div>
            <h3 className="font-bold text-white">Privacy First</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              No remote telemetry tracking. Raw events are aggregated directly on your server, ensuring total control.
            </p>
          </div>

          <div className="p-6 rounded-xl bg-slate-900/40 border border-slate-900 shadow-lg space-y-3">
            <div className="w-10 h-10 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center">
              <Zap className="w-5 h-5" />
            </div>
            <h3 className="font-bold text-white">Real-Time Ingestion</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              Automatic clock drift correction, timezone normalization, and SHA256-based event deduplication.
            </p>
          </div>

          <div className="p-6 rounded-xl bg-slate-900/40 border border-slate-900 shadow-lg space-y-3">
            <div className="w-10 h-10 rounded-lg bg-emerald-500/10 text-emerald-400 flex items-center justify-center">
              <Layout className="w-5 h-5" />
            </div>
            <h3 className="font-bold text-white">Stunning Timelines</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              Unified Gantt charts, productivity heatmaps, and trend tracking visually integrated into one view.
            </p>
          </div>

        </div>
      </main>

      {/* Footer */}
      <footer className="border-t border-slate-900/50 py-8 text-center text-xs text-slate-500 relative z-10">
        &copy; {new Date().getFullYear()} LifeLens. Built for developers with &hearts;.
      </footer>

    </div>
  );
}

