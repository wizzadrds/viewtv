using System;
using System.IO;
using System.IO.Pipes;
using System.Threading;
using System.Threading.Tasks;
using System.Diagnostics;

public static class ViewtvPersistentPipeTest0055 {
    private static bool TimeoutOnce(string name, byte[] key, int ms) {
        using (var server = new NamedPipeServerStream(name, PipeDirection.In, 1, PipeTransmissionMode.Byte, PipeOptions.Asynchronous))
        using (var client = new NamedPipeClientStream(".", name, PipeDirection.Out, PipeOptions.None)) {
            var accept = Task.Factory.StartNew(() => server.WaitForConnection());
            client.Connect(1000);
            if (!accept.Wait(1000)) return false;
            var sw = Stopwatch.StartNew();
            bool ok = ViewtvCancelable0055.Verify(server, key, ms);
            sw.Stop();
            if (ok) return false;
            if (sw.ElapsedMilliseconds < ms - 80 || sw.ElapsedMilliseconds > ms + 1000) return false;
            try { client.WriteByte(1); client.Flush(); return false; }
            catch (IOException) { return true; }
            catch (ObjectDisposedException) { return true; }
        }
    }

    private static bool ValidOnce(string name, byte[] key, byte[] frame) {
        using (var server = new NamedPipeServerStream(name, PipeDirection.In, 1, PipeTransmissionMode.Byte, PipeOptions.Asynchronous))
        using (var client = new NamedPipeClientStream(".", name, PipeDirection.Out, PipeOptions.None)) {
            var accept = Task.Factory.StartNew(() => server.WaitForConnection());
            client.Connect(1000);
            if (!accept.Wait(1000)) return false;
            var writer = Task.Factory.StartNew(() => { client.Write(frame,0,frame.Length); client.Flush(); client.Close(); });
            bool ok = ViewtvCancelable0055.Verify(server, key, 1000);
            if (!writer.Wait(1000)) return false;
            return ok;
        }
    }

    public static int Main(string[] args) {
        if(args.Length != 1) return 30;
        byte[] frame;
        try { frame = Convert.FromBase64String(args[0]); } catch { return 31; }
        var key = System.Text.Encoding.ASCII.GetBytes(new string('k', 32));

        for(int i=0;i<5;i++) {
            if(!TimeoutOnce("viewtv-0055-persist-timeout-"+Guid.NewGuid().ToString("N"), key, 150)) return 32+i;
        }
        if(!ValidOnce("viewtv-0055-persist-valid-"+Guid.NewGuid().ToString("N"), key, frame)) return 40;
        Console.WriteLine("PERSISTENT_RECOVERY_PASS=5_TIMEOUTS_PLUS_VALID");
        return 0;
    }
}
