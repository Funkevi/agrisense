using System;
using System.IO;
using System.Diagnostics;
using System.Windows.Forms;
using System.Security.Cryptography;
using System.IO.Compression;
[assembly:System.Reflection.AssemblyVersion("0.1.8.0")]
[assembly:System.Reflection.AssemblyProduct("AgriSense")]
class App {
 const string root=@"D:\Chatgpt projects\AgriVision-AI";
 static string Check(string p){
 if(!p.StartsWith(root+@"\")||Path.GetFullPath(p)!=p||p.Substring(3).Contains(":")) throw new IOException("Outside workspace");
 for(string q=p;q!=null;q=Path.GetDirectoryName(q))
 if((Directory.Exists(q)||File.Exists(q))&&(File.GetAttributes(q)&FileAttributes.ReparsePoint)!=0)throw new IOException("Linked path");
 return p;}
 static int Main(string[] args){
 try{
 string home=Check(AppDomain.CurrentDomain.BaseDirectory.TrimEnd('\\'));
 string temp=Check(root+@"\.local\temp");
 Directory.CreateDirectory(temp);
 Directory.CreateDirectory(Check(root+@"\runtime"));
 foreach(string key in "TEMP TMP TMPDIR USERPROFILE HOME APPDATA LOCALAPPDATA XDG_CACHE_HOME PYTHONPYCACHEPREFIX".Split(' ')) Environment.SetEnvironmentVariable(key,temp);
 Directory.SetCurrentDirectory(root);
#if SETUP
 string zip=Check(home+@"\AgriSense-0.1.8.zip");
 using(var s=File.OpenRead(zip))if(BitConverter.ToString(SHA256.Create().ComputeHash(s)).Replace("-","")!="HASHVALUE")throw new IOException("Archive checksum mismatch");
 string target=Check(root+@"\installed");
 if(Directory.Exists(target))throw new IOException("Existing installation preserved");
 string stage=Check(root+@"\.local\stage-"+Guid.NewGuid().ToString("N"));
 using(var archive=ZipFile.OpenRead(zip)){
 var names=new System.Collections.Generic.HashSet<string>(StringComparer.OrdinalIgnoreCase);
 long expanded=0;
 foreach(var entry in archive.Entries){
 string relative=entry.FullName.Replace('/','\\').TrimEnd('\\');
 string path=Check(Path.Combine(stage,relative));
 if(!path.StartsWith(stage+@"\")||!names.Add(path)||entry.Length>500000000||entry.Length>1500000000-expanded)throw new IOException("Invalid archive entry");
 expanded+=entry.Length;
 }
 if(new DriveInfo("D").AvailableFreeSpace<expanded+268435456)throw new IOException("Insufficient space");
 }
 ZipFile.ExtractToDirectory(zip,stage);
 Directory.Move(stage,target);
 if(args.Length==0)MessageBox.Show("Installed AgriSense in the project installed folder.","AgriSense");
 return 0;
#else
 string mode=args.Length==0?"":args[0];
 if(mode!=""&&mode!="--capture"&&mode!="--pilot")return 2;
 string script=mode=="--pilot"?"pilot.py":"view.py";
 var start=new ProcessStartInfo(Check(home+@"\runtime\python.exe"),"-B \""+Check(home+@"\src\"+script)+"\" "+(mode=="--pilot"?"pilot":mode));
 start.UseShellExecute=false;start.CreateNoWindow=true;start.WorkingDirectory=root;
 using(var p=Process.Start(start)){p.WaitForExit();return p.ExitCode;}
#endif
 }catch(Exception e){if(args.Length==0)MessageBox.Show(e.Message,"AgriSense");return 1;}
 }
}


