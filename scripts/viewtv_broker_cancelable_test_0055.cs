using System;
using System.IO;
using System.Threading;
using System.Diagnostics;

public sealed class ViewtvBlockingStream0055 : Stream {
    private readonly ManualResetEvent _release = new ManualResetEvent(false);
    public readonly ManualResetEvent Entered = new ManualResetEvent(false);
    public readonly ManualResetEvent Exited = new ManualResetEvent(false);
    private volatile bool _disposed;

    public override bool CanRead { get { return true; } }
    public override bool CanSeek { get { return false; } }
    public override bool CanWrite { get { return false; } }
    public override long Length { get { throw new NotSupportedException(); } }
    public override long Position { get { throw new NotSupportedException(); } set { throw new NotSupportedException(); } }
    public override void Flush() {}
    public override int Read(byte[] buffer, int offset, int count) {
        Entered.Set();
        _release.WaitOne();
        try {
            if (_disposed) throw new ObjectDisposedException("ViewtvBlockingStream0055");
            return 0;
        } finally {
            Exited.Set();
        }
    }
    protected override void Dispose(bool disposing) {
        _disposed = true;
        _release.Set();
        base.Dispose(disposing);
    }
    public override long Seek(long offset, SeekOrigin origin) { throw new NotSupportedException(); }
    public override void SetLength(long value) { throw new NotSupportedException(); }
    public override void Write(byte[] buffer, int offset, int count) { throw new NotSupportedException(); }
}

public static class ViewtvCancelableTest0055 {
    public static int Main() {
        var key = System.Text.Encoding.ASCII.GetBytes(new string('k', 32));
        var s = new ViewtvBlockingStream0055();
        var sw = Stopwatch.StartNew();
        bool result = ViewtvCancelable0055.Verify(s, key, 200);
        sw.Stop();
        if (result) return 10;
        if (!s.Entered.WaitOne(0)) return 11;
        if (!s.Exited.WaitOne(1000)) return 12;
        if (sw.ElapsedMilliseconds < 150 || sw.ElapsedMilliseconds > 1200) return 13;
        Console.WriteLine("CANCEL_BLOCKED_READ_PASS_MS=" + sw.ElapsedMilliseconds);
        return 0;
    }
}
