import React, { useState, useEffect } from "react";
import axios from "axios";
import { motion, AnimatePresence } from "framer-motion";
import { 
  Plus, 
  Trash2, 
  RefreshCw, 
  BrainCircuit, 
  Cpu, 
  Layers, 
  Activity,
  AlertTriangle,
  Zap
} from "lucide-react";

interface MemoryBlock {
  id: string;
  text: string;
  tokens: number;
  importance: number;
  recency: number;
  relevance: number;
  priority_score: number;
  status: "active" | "summarized" | "dropped";
  summary?: string;
}

const App = () => {
  const [blocks, setBlocks] = useState<MemoryBlock[]>([]);
  const [inputText, setInputText] = useState("");
  const [inputImportance, setInputImportance] = useState(0.8);
  const [totalTokens, setTotalTokens] = useState(0);
  const [tokenLimit, setTokenLimit] = useState(100);
  const [loading, setLoading] = useState(false);

  const fetchMemory = async () => {
    try {
      const res = await axios.get("http://localhost:8000/api/memory");
      setBlocks(res.data.blocks);
      setTotalTokens(res.data.total_tokens);
      setTokenLimit(res.data.limit);
    } catch (err) {
      console.error("Internal API Connection Error", err);
    }
  };

  useEffect(() => {
    fetchMemory();
  }, []);

  const addBlock = async () => {
    if (!inputText) return;
    setLoading(true);
    try {
      await axios.post("http://localhost:8000/api/add", {
        text: inputText,
        tokens: inputText.split(" ").length * 5, // Simulated token count
        importance: inputImportance
      });
      setInputText("");
      await fetchMemory();
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const clearMemory = async () => {
    await axios.post("http://localhost:8000/api/clear");
    fetchMemory();
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case "active": return "var(--accent-blue)";
      case "summarized": return "var(--accent-amber)";
      default: return "#475569";
    }
  };

  return (
    <div className="min-h-screen p-4 md:p-8 flex flex-col gap-6">
      {/* Header */}
      <header className="flex flex-col md:flex-row justify-between items-center gap-4 border-b border-slate-800 pb-6">
        <div className="flex items-center gap-3">
          <div className="p-2 bg-indigo-500 rounded-lg shadow-lg shadow-indigo-500/30">
            <BrainCircuit size={28} className="text-white" />
          </div>
          <div>
            <h1 className="text-2xl font-bold tracking-tight bg-gradient-to-r from-white to-slate-400 bg-clip-text text-transparent">
              Memory Prioritization Engine
            </h1>
            <p className="text-slate-400 text-sm">Context-Aware Chunk Scoring & Weighting</p>
          </div>
        </div>
        
        <div className="flex items-center gap-4 bg-slate-900/50 p-1.5 rounded-xl border border-slate-800">
          <div className="px-4 py-2">
            <p className="text-[10px] uppercase tracking-widest text-slate-500 font-bold mb-1">Total Payload</p>
            <div className="flex items-end gap-1">
              <span className="text-xl font-bold font-mono text-cyan-400">{totalTokens}</span>
              <span className="text-xs text-slate-500 mb-1 font-mono">/ {tokenLimit} tokens</span>
            </div>
          </div>
          <div className="h-10 w-px bg-slate-800" />
          <button 
            onClick={clearMemory}
            className="p-3 text-slate-400 hover:text-red-400 transition-colors tooltip"
            title="Clear Memory"
          >
            <Trash2 size={20} />
          </button>
        </div>
      </header>

      <main className="grid grid-cols-1 lg:grid-cols-12 gap-6 flex-1">
        {/* Memory Stream (Left) */}
        <section className="lg:col-span-12 xl:col-span-8 flex flex-col gap-4">
          <div className="glass-card p-6 flex flex-col gap-4 relative overflow-hidden group">
            <div className="absolute top-0 right-0 p-4 opacity-5 group-hover:opacity-10 transition-opacity">
                <Cpu size={120} />
            </div>
            
            <div className="flex gap-4">
              <textarea 
                value={inputText}
                onChange={(e) => setInputText(e.target.value)}
                placeholder="Append new context block..."
                className="w-full bg-slate-800/50 border border-slate-700 rounded-lg p-3 text-slate-200 focus:outline-none focus:ring-2 focus:ring-indigo-500/50 resize-none h-24 transition-all"
              />
              <div className="flex flex-col gap-2 w-32">
                <label className="text-xs text-slate-400 font-medium">Importance</label>
                <input 
                  type="range" min="0" max="1" step="0.1" 
                  value={inputImportance}
                  onChange={(e) => setInputImportance(parseFloat(e.target.value))}
                  className="accent-indigo-500"
                />
                <span className="text-center font-mono text-indigo-400 text-lg">{(inputImportance * 100).toFixed(0)}%</span>
                <button 
                  onClick={addBlock}
                  disabled={loading || !inputText}
                  className="mt-auto bg-indigo-600 hover:bg-indigo-500 disabled:opacity-50 disabled:cursor-not-allowed py-2 rounded-lg flex items-center justify-center transition-all shadow-lg shadow-indigo-600/20 active:scale-95 text-sm font-bold"
                >
                  <Plus size={18} /> Add
                </button>
              </div>
            </div>
          </div>

          <div className="flex flex-col gap-4">
            <h3 className="text-sm font-bold text-slate-500 uppercase tracking-widest flex items-center gap-2">
              <Layers size={14} /> Context Stack
            </h3>
            
            <div className="flex flex-col gap-3">
              <AnimatePresence initial={false}>
                {blocks.slice().reverse().map((block) => (
                  <motion.div
                    key={block.id}
                    initial={{ opacity: 0, x: -20 }}
                    animate={{ opacity: 1, x: 0 }}
                    exit={{ opacity: 0, scale: 0.95 }}
                    layout
                    className={`p-4 rounded-xl border relative overflow-hidden transition-all ${
                      block.status === "active" ? "context-block-active glow-blue" : 
                      block.status === "summarized" ? "context-block-summarized brightness-90" : 
                      "context-block-dropped"
                    }`}
                  >
                    <div className="flex justify-between items-start mb-2">
                      <div className="flex items-center gap-2">
                        <span className={`px-2 py-0.5 rounded text-[10px] font-bold uppercase ${
                          block.status === "active" ? "bg-cyan-500/20 text-cyan-400" : 
                          block.status === "summarized" ? "bg-amber-500/20 text-amber-400" : 
                          "bg-slate-700 text-slate-400"
                        }`}>
                          {block.status}
                        </span>
                        <span className="text-[10px] font-mono text-slate-500">ID: {block.id.slice(0, 8)}</span>
                      </div>
                      <div className="flex items-center gap-1 text-[10px] font-mono font-bold">
                        <Activity size={10} className="text-indigo-400" />
                        <span className="text-indigo-400">SR: {(block.priority_score * 100).toFixed(0)}</span>
                      </div>
                    </div>

                    <p className={`text-sm leading-relaxed ${block.status === 'dropped' ? 'text-slate-500' : 'text-slate-200'}`}>
                      {block.status === "summarized" ? (
                        <span className="italic">
                          <Zap size={10} className="inline mr-1 text-amber-500" />
                          {block.summary}
                        </span>
                      ) : block.text}
                    </p>

                    {/* Progress Bar for Score */}
                    <div className="mt-3 h-1 w-full bg-slate-800 rounded-full overflow-hidden">
                        <div 
                          className="h-full bg-indigo-500" 
                          style={{ width: `${block.priority_score * 100}%` }}
                        />
                    </div>
                  </motion.div>
                ))}
              </AnimatePresence>
            </div>
          </div>
        </section>

        {/* Scoring Panel (Right) */}
        <section className="lg:col-span-12 xl:col-span-4 flex flex-col gap-6">
          <div className="glass-card p-6 flex flex-col gap-6 h-fit bg-gradient-to-b from-slate-900/80 to-slate-900/40">
            <h3 className="text-lg font-bold flex items-center gap-2">
              <Activity size={20} className="text-indigo-400" /> Scoring Metrics
            </h3>

            <div className="space-y-6">
              <div className="space-y-3">
                <div className="flex justify-between text-xs font-bold uppercase tracking-wider text-slate-500">
                  <span>Recency (Weight: 40%)</span>
                  <span className="text-slate-300 font-mono">Decay: 0.2/step</span>
                </div>
                <div className="flex flex-wrap gap-2 text-[10px] font-mono">
                  {blocks.map(b => (
                    <div key={b.id} className="h-6 w-8 bg-slate-800 border border-slate-700 rounded flex items-center justify-center text-slate-400 tooltip" title={`Recency: ${b.recency.toFixed(2)}`}>
                        {(b.recency * 100).toFixed(0)}
                    </div>
                  ))}
                </div>
              </div>

              <div className="space-y-3">
                <div className="flex justify-between text-xs font-bold uppercase tracking-wider text-slate-500">
                  <span>Importance (Weight: 40%)</span>
                  <span className="text-slate-300 font-mono flex items-center gap-1"><AlertTriangle size={10} /> User Defined</span>
                </div>
                <div className="flex flex-col gap-2">
                  {blocks.slice(-5).map(b => (
                    <div key={b.id} className="flex items-center gap-2">
                      <div className="flex-1 h-1.5 bg-slate-800 rounded-full overflow-hidden">
                        <div className="h-full bg-purple-500" style={{ width: `${b.importance * 100}%` }} />
                      </div>
                      <span className="text-[10px] font-mono text-slate-400">{(b.importance * 100).toFixed(0)}%</span>
                    </div>
                  ))}
                </div>
              </div>

              <div className="p-4 border border-indigo-500/20 bg-indigo-500/5 rounded-xl">
                 <h4 className="text-xs font-bold text-indigo-400 mb-2 flex items-center gap-1">
                   <BrainCircuit size={12} /> Optimization Strategy
                 </h4>
                 <p className="text-[11px] text-slate-400 leading-relaxed italic">
                   Prioritizing high importance and recency. Blocks meeting &lt; 30% of priority threshold are automatically summarized or dropped to maintain {tokenLimit} token budget.
                 </p>
              </div>
            </div>
          </div>
        </section>
      </main>
    </div>
  );
};

export default App;
