'use client';

import { useState, useEffect } from 'react';
import { useAuth } from '@clerk/nextjs';
import { apiFetch } from '@/lib/api';
import { Key, Trash2, Plus, Copy, Check, ShieldAlert, ArrowLeft } from 'lucide-react';
import Link from 'next/link';

interface APIKey {
  id: string;
  name: string;
  prefix: string;
  created_at: string;
  expires_at: string;
  is_active: boolean;
}

export default function SettingsPage() {
  const { getToken } = useAuth();
  const [keys, setKeys] = useState<APIKey[]>([]);
  const [newKeyName, setNewKeyName] = useState('');
  const [loading, setLoading] = useState(true);
  const [creating, setCreating] = useState(false);
  const [error, setError] = useState<string | null>(null);
  
  // States for the newly created key modal
  const [generatedKey, setGeneratedKey] = useState<string | null>(null);
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    fetchKeys();
  }, []);

  const fetchKeys = async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await apiFetch('/api/v1/auth/keys/', {}, getToken);
      if (res.ok) {
        const data = await res.json();
        setKeys(data);
      } else {
        setError('Failed to load API keys. Make sure the backend server is running.');
      }
    } catch (e) {
      setError('Connection to backend failed. Please verify Django settings.');
    } finally {
      setLoading(false);
    }
  };

  const handleGenerateKey = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newKeyName.trim()) return;
    setCreating(true);
    setError(null);
    try {
      const res = await apiFetch('/api/v1/auth/keys/', {
        method: 'POST',
        body: JSON.stringify({ name: newKeyName })
      }, getToken);
      
      if (res.ok) {
        const data = await res.json();
        setGeneratedKey(data.secret_key);
        setNewKeyName('');
        // Reload keys list
        fetchKeys();
      } else {
        setError('Failed to generate key. Please check parameters.');
      }
    } catch (e) {
      setError('Connection failed. Unable to create key.');
    } finally {
      setCreating(false);
    }
  };

  const handleRevokeKey = async (id: string) => {
    if (!confirm('Are you sure you want to revoke this API key? This action is permanent and collectors using this key will immediately fail authentication.')) {
      return;
    }
    setError(null);
    try {
      const res = await apiFetch(`/api/v1/auth/keys/${id}/`, {
        method: 'DELETE'
      }, getToken);
      
      if (res.ok) {
        setKeys(keys.filter(k => k.id !== id));
      } else {
        setError('Failed to revoke API key.');
      }
    } catch (e) {
      setError('Connection failed. Unable to revoke key.');
    }
  };

  const copyToClipboard = () => {
    if (!generatedKey) return;
    navigator.clipboard.writeText(generatedKey);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="flex-1 min-h-screen bg-background text-foreground py-8 px-4 sm:px-6 lg:px-8">
      <div className="max-w-4xl mx-auto space-y-8">
        
        {/* Header */}
        <div className="flex items-center justify-between">
          <div className="space-y-1">
            <div className="flex items-center space-x-2">
              <Link href="/dashboard" className="text-muted-foreground hover:text-foreground transition-colors flex items-center gap-1 text-sm mr-2">
                <ArrowLeft className="w-4 h-4" /> Back to Dashboard
              </Link>
            </div>
            <h1 className="text-3xl font-extrabold tracking-tight glow-text-blue text-white">
              Settings & Developer API Access
            </h1>
            <p className="text-muted-foreground text-sm max-w-2xl">
              Manage personal developer access keys. Use these keys to authorize custom activity collectors (e.g., local python sync watchers) to push telemetry data to your timeline.
            </p>
          </div>
        </div>

        {/* Global Error Banner */}
        {error && (
          <div className="p-4 rounded-lg bg-destructive/15 border border-destructive/30 flex items-start space-x-3 text-destructive-foreground">
            <ShieldAlert className="w-5 h-5 flex-shrink-0 mt-0.5 text-red-500" />
            <div>
              <p className="font-semibold">System Notice</p>
              <p className="text-sm opacity-90">{error}</p>
            </div>
          </div>
        )}

        {/* Key Generator Widget */}
        <div className="glass-card glass-card-hover p-6 rounded-xl border border-border shadow-xl">
          <h2 className="text-lg font-bold text-white mb-4 flex items-center gap-2">
            <Plus className="w-5 h-5 text-blue-400" /> Generate New API Key
          </h2>
          <form onSubmit={handleGenerateKey} className="flex flex-col sm:flex-row gap-3">
            <input
              type="text"
              placeholder="e.g. Home Desktop Windows, Laptop Linux"
              value={newKeyName}
              onChange={(e) => setNewKeyName(e.target.value)}
              className="flex-1 px-4 py-2 rounded-lg bg-slate-900 border border-border text-white placeholder-slate-500 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all"
              required
              disabled={creating}
            />
            <button
              type="submit"
              disabled={creating}
              className="px-5 py-2 rounded-lg bg-white text-slate-950 font-semibold hover:bg-slate-200 transition-colors flex items-center justify-center gap-2 disabled:opacity-50"
            >
              {creating ? 'Generating...' : 'Create API Key'}
            </button>
          </form>
        </div>

        {/* API Key Modal (Shown once) */}
        {generatedKey && (
          <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/80 backdrop-blur-sm">
            <div className="glass-card max-w-lg w-full p-6 rounded-xl border border-blue-500/30 shadow-2xl relative space-y-4">
              <div className="flex items-center space-x-3 text-amber-400">
                <ShieldAlert className="w-6 h-6 flex-shrink-0" />
                <h3 className="text-lg font-bold text-white">Save Your API Key</h3>
              </div>
              <p className="text-sm text-muted-foreground">
                Please copy this key now. For security reasons, it cannot be recovered or shown again.
              </p>
              <div className="flex items-center bg-slate-950 p-3 rounded-lg border border-border select-all font-mono text-sm text-emerald-400 break-all">
                {generatedKey}
              </div>
              <div className="flex flex-col sm:flex-row justify-end gap-3">
                <button
                  onClick={copyToClipboard}
                  className="px-4 py-2 rounded-lg bg-blue-600 hover:bg-blue-500 text-white font-medium flex items-center justify-center gap-2 transition-colors"
                >
                  {copied ? (
                    <>
                      <Check className="w-4 h-4" /> Copied!
                    </>
                  ) : (
                    <>
                      <Copy className="w-4 h-4" /> Copy Key
                    </>
                  )}
                </button>
                <button
                  onClick={() => setGeneratedKey(null)}
                  className="px-4 py-2 rounded-lg bg-slate-800 hover:bg-slate-700 text-white font-medium transition-colors"
                >
                  I have saved this key
                </button>
              </div>
            </div>
          </div>
        )}

        {/* Existing Keys Table */}
        <div className="glass-card rounded-xl border border-border shadow-xl overflow-hidden">
          <div className="px-6 py-4 border-b border-border bg-slate-950/30 flex items-center gap-2">
            <Key className="w-5 h-5 text-emerald-400" />
            <h2 className="text-lg font-bold text-white">Active Access Tokens</h2>
          </div>
          
          {loading ? (
            <div className="p-8 text-center text-muted-foreground text-sm">
              Loading active keys...
            </div>
          ) : keys.length === 0 ? (
            <div className="p-8 text-center text-muted-foreground text-sm">
              No developer access tokens generated yet. Creating one enables ActivityWatch syncing.
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="min-w-full divide-y divide-border">
                <thead className="bg-slate-950/50">
                  <tr>
                    <th className="px-6 py-3 text-left text-xs font-semibold text-muted-foreground uppercase tracking-wider">Name</th>
                    <th className="px-6 py-3 text-left text-xs font-semibold text-muted-foreground uppercase tracking-wider">Prefix Identifier</th>
                    <th className="px-6 py-3 text-left text-xs font-semibold text-muted-foreground uppercase tracking-wider">Created At</th>
                    <th className="px-6 py-3 text-right text-xs font-semibold text-muted-foreground uppercase tracking-wider">Action</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-border bg-transparent">
                  {keys.map((key) => (
                    <tr key={key.id} className="hover:bg-slate-950/20 transition-colors">
                      <td className="px-6 py-4 whitespace-nowrap text-sm font-semibold text-white">
                        {key.name}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm font-mono text-slate-400">
                        {key.prefix}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-muted-foreground">
                        {new Date(key.created_at).toLocaleDateString(undefined, {
                          year: 'numeric',
                          month: 'short',
                          day: 'numeric'
                        })}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-right text-sm">
                        <button
                          onClick={() => handleRevokeKey(key.id)}
                          className="text-red-400 hover:text-red-300 font-medium transition-colors inline-flex items-center gap-1.5 cursor-pointer"
                        >
                          <Trash2 className="w-4 h-4" /> Revoke
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>

      </div>
    </div>
  );
}
