using System;
using System.IO;
using System.IO.Pipes;
using System.Threading;
using System.Diagnostics;

public static class ViewtvPipeCancelTest0055 {
    public static int Main() {
        string name = "viewtv-0055-cancel-" + Guid.NewGuid().ToString("N");
        using (var server = new NamedPipeServerStream(name, PipeDirection.In, 1, PipeTransmissionMode.Byte, PipeOptions.Asynchronous))
        using (var client = new NamedPipeClientStream(".", name, PipeDirection.Out, PipeOptions.None)) {
            var accept = System.Threading.Tasks.Task.Factory.StartNew(() => server.WaitForConnection());
            client.Connect(1000);
            if (!accept.Wait(1000)) return 20;

            var key = System.Text.Encoding.ASCII.GetBytes(new string('k', 32));
            var sw = Stopwatch.StartNew();
            bool result = ViewtvCancelable0055.Verify(server, key, 250);
            sw.Stop();

            if (result) return 21;
            if (sw.ElapsedMilliseconds < 180 || sw.ElapsedMilliseconds > 1500) return 22;
            try {
                client.WriteByte(1);
                client.Flush();
            } catch (IOException) {
                Console.WriteLine("PIPE_CANCEL_PASS_MS=" + sw.ElapsedMilliseconds);
                return 0;
            } catch (ObjectDisposedException) {
                Console.WriteLine("PIPE_CANCEL_PASS_MS=" + sw.ElapsedMilliseconds);
                return 0;
            }
            return 23;
        }
    }
}
