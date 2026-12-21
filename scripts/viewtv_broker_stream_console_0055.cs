using System;
using System.IO;
using System.Text;
public static class ViewtvStreamConsole0055 {
    public static int Main() {
        var key=Encoding.ASCII.GetBytes(new string('k',32));
        for(int i=0;i<2;i++) {
            string line=Console.ReadLine();
            if(line==null || line.Length>728) return 1;
            byte[] frame;
            try { frame=Convert.FromBase64String(line); } catch(FormatException) { return 2; }
            using(var s=new MemoryStream(frame)) {
                if(!ViewtvReceiver0055.VerifyOne(s,key) || s.Position!=s.Length) return 3;
            }
        }
        if(Console.ReadLine()!=null) return 4;
        Console.WriteLine("DOCKER_WINDOWS_STREAM_PASS=2");
        return 0;
    }
}
