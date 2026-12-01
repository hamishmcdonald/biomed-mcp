import { spawn, type ChildProcessWithoutNullStreams } from "node:child_process";
import path from "node:path";
import readline from "node:readline";

type Pending = { resolve: (v: Float32Array | null) => void; timer: NodeJS.Timeout };

/** Query embedder backed by a persistent Python sentence-transformers process. */
export class Embedder {
  private proc: ChildProcessWithoutNullStreams | null = null;
  private pending = new Map<number, Pending>();
  private nextId = 1;
  private readyPromise: Promise<boolean>;
  private alive = false;

  constructor(serviceRoot: string, model: string) {
    this.readyPromise = new Promise((resolve) => {
      try {
        const python = process.env.PYTHON || "python";
        this.proc = spawn(python, [path.join(serviceRoot, "embed_server.py"), model], {
          stdio: ["pipe", "pipe", "pipe"],
          env: { ...process.env, PYTHONIOENCODING: "utf-8" },
        });
      } catch (err) {
        console.error("embedder spawn failed; semantic search disabled", err);
        resolve(false);
        return;
      }
      const proc = this.proc;
      const startTimer = setTimeout(() => resolve(false), 120_000);
      proc.stderr.on("data", () => {});
      proc.on("error", (err) => {
        console.error("embedder error; semantic search disabled", err.message);
        clearTimeout(startTimer);
        resolve(false);
      });
      proc.on("exit", () => {
        this.alive = false;
        for (const [, p] of this.pending) {
          clearTimeout(p.timer);
          p.resolve(null);
        }
        this.pending.clear();
        clearTimeout(startTimer);
        resolve(false);
      });
      readline.createInterface({ input: proc.stdout }).on("line", (line) => {
        let msg: { ready?: boolean; id?: number; vec?: number[] };
        try {
          msg = JSON.parse(line);
        } catch {
          return;
        }
        if (msg.ready) {
          this.alive = true;
          clearTimeout(startTimer);
          resolve(true);
          return;
        }
        if (typeof msg.id !== "number") return;
        const p = this.pending.get(msg.id);
        if (!p) return;
        this.pending.delete(msg.id);
        clearTimeout(p.timer);
        p.resolve(msg.vec ? Float32Array.from(msg.vec) : null);
      });
    });
  }

  ready(): Promise<boolean> {
    return this.readyPromise;
  }

  get available(): boolean {
    return this.alive;
  }

  async embed(text: string, timeoutMs = 10_000): Promise<Float32Array | null> {
    if (!(await this.readyPromise) || !this.proc || !this.alive) return null;
    const id = this.nextId++;
    return new Promise((resolve) => {
      const timer = setTimeout(() => {
        this.pending.delete(id);
        resolve(null);
      }, timeoutMs);
      this.pending.set(id, { resolve, timer });
      this.proc!.stdin.write(JSON.stringify({ id, text }) + "\n");
    });
  }

  close(): void {
    this.proc?.kill();
  }
}
