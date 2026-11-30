param(
    [string]$FilePath,
    [string]$Title,
    [string]$Subject,
    [string]$Tags,
    [string]$Comments
)

$ExifToolExe = "$PSScriptRoot\exiftool.exe"

if (-not (Test-Path $ExifToolExe)) {
    Write-Host "Erro: exiftool.exe não encontrado na pasta da skill."
    exit 1
}

Write-Host "Aplicando metadados no arquivo: $FilePath"

$ArgsFile = "$PSScriptRoot\args.txt"

# Usamos um arquivo de argumentos (args.txt) gravado em UTF-8 para o exiftool processar caracteres como ã, ç, é corretamente no Windows, sem corromper.
$lines = @(
    "-charset",
    "utf8",
    "-overwrite_original",
    "-Title=$Title",
    "-XPTitle=$Title",
    "-ItemList:Title=$Title",
    "-Subject=$Subject",
    "-XPSubject=$Subject",
    "-Description=$Subject",
    "-Rating=5",
    "-XPRating=5",
    "-UserData:Rating=5",
    "-Keywords=$Tags",
    "-XPKeywords=$Tags",
    "-ItemList:Keyword=$Tags",
    "-UserComment=$Comments",
    "-XPComment=$Comments",
    "-ItemList:Comment=$Comments",
    $FilePath
)

[System.IO.File]::WriteAllLines($ArgsFile, $lines, [System.Text.Encoding]::UTF8)

& $ExifToolExe -@ $ArgsFile
if ($LASTEXITCODE -eq 0) {
    Write-Host "Metadados aplicados com sucesso!"
} else {
    Write-Host "Falha ao aplicar metadados."
}

Remove-Item $ArgsFile -Force
