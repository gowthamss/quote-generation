Set objFSO = CreateObject("Scripting.FileSystemObject")
strScriptPath = objFSO.GetParentFolderName(WScript.ScriptFullName)
strBatchFile = objFSO.BuildPath(strScriptPath, "run_quote.bat")

Set objShell = CreateObject("WScript.Shell")
objShell.Run strBatchFile, 0, False
