using System;
using System.IO;
using System.Text;
public static class ViewtvStreamConsole0055 {
    public static int Main() {
        var task=System.Threading.Tasks.Task.Factory.StartNew<int>(VerifyInput);
        if(!task.Wait(5000)) return 5;
        int result=task.Result;
        if(result==0) Console.WriteLine("DOCKER_WINDOWS_STREAM_PASS=2");
        return result;
    }
    private static int VerifyInput() {
        var key=Encoding.ASCII.GetBytes(new string('k',32));
        for(int i=0;i<2;i++) {
            var lineBuffer=new StringBuilder(728);
            int ch;
            while((ch=Console.Read())!=-1 && ch!=10) {
                if(ch==13) {
                    if(Console.Read()!=10) return 1;
                    ch=10;
                    break;
                }
                if(lineBuffer.Length>=728) return 1;
                lineBuffer.Append((char)ch);
            }
            if(ch==-1) return 1;
            string line=lineBuffer.ToString();
            byte[] frame;
            try { frame=Convert.FromBase64String(line); } catch(FormatException) { return 2; }
            using(var s=new MemoryStream(frame)) {
                if(!ViewtvReceiver0055.VerifyOne(s,key) || s.Position!=s.Length) return 3;
            }
        }
        if(Console.Read()!=-1) return 4;
        return 0;
    }
}
