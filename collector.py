from bcc import BPF
from datetime import datetime

LOGFILE = "syscalls.log"

program = r"""
TRACEPOINT_PROBE(syscalls, sys_enter_execve) {
    char filename[256];
    bpf_probe_read_user_str(filename, sizeof(filename), args->filename);
    bpf_trace_printk("EXEC:%s\n", filename);
    return 0;
}
"""

b = BPF(text=program)
print("🔥 Syscall Tracepoint Hunter Started (Tracepoint Mode — fully compatible)")

with open(LOGFILE, "a") as log:
    while True:
        try:
            (task, pid, cpu, flags, ts, msg) = b.trace_fields()
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            line = f"{now} | PID {pid} | {msg.decode('utf-8', 'ignore').strip()}"
            print(line)
            log.write(line + "\n")

        except KeyboardInterrupt:
            print("Stopping...")
            break
