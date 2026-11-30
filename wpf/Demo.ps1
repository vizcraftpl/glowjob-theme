# The GlowJob WPF styles on common controls, without a build: Windows PowerShell 5.1 (it runs on .NET Framework,
# which includes WPF).   Run:  powershell -STA -File wpf\Demo.ps1  [-Shot out.png]
param([string]$Shot)
Add-Type -AssemblyName PresentationFramework, PresentationCore, WindowsBase
$dictUri = ([Uri](Join-Path $PSScriptRoot "GlowJob.xaml")).AbsoluteUri

$xaml = @'
<Grid xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="16">
  <Grid.Resources>
    <ResourceDictionary><ResourceDictionary.MergedDictionaries>
      <ResourceDictionary Source="DICT"/>
    </ResourceDictionary.MergedDictionaries></ResourceDictionary>
  </Grid.Resources>
  <Grid.RowDefinitions><RowDefinition Height="Auto"/><RowDefinition Height="*"/><RowDefinition Height="Auto"/></Grid.RowDefinitions>
  <Grid.ColumnDefinitions><ColumnDefinition/><ColumnDefinition/></Grid.ColumnDefinitions>
  <TextBlock Grid.ColumnSpan="2" FontSize="26" FontWeight="Bold" Margin="0,0,0,12">
    <Run Text="Glow" Foreground="{StaticResource GjGoldBrush}"/><Run Text="Job" Foreground="{StaticResource GjPinkSoftBrush}"/>
  </TextBlock>
  <Border Grid.Row="1" Style="{StaticResource GjCard}" Margin="0,0,8,0">
    <StackPanel>
      <TextBlock Text="Mode" Style="{StaticResource GjMuted}" Margin="0,0,0,8"/>
      <UniformGrid Columns="2">
        <ToggleButton Style="{StaticResource GjTile}" Margin="0,0,6,6">
          <StackPanel><TextBlock Text="Relight" FontWeight="SemiBold"/><TextBlock Text="New light, same photo" FontSize="11" Style="{StaticResource GjMuted}"/></StackPanel>
        </ToggleButton>
        <ToggleButton Style="{StaticResource GjTile}" IsChecked="True" Margin="0,0,0,6">
          <StackPanel><TextBlock Text="Cut-out" FontWeight="SemiBold"/><TextBlock Text="Transparent PNG" FontSize="11" Foreground="{StaticResource GjPinkSoftBrush}"/></StackPanel>
        </ToggleButton>
      </UniformGrid>
      <TextBox Text="Or describe a place…" Margin="0,8,0,8"/>
      <CheckBox Content="Upscale 2×" IsChecked="True" Margin="0,0,0,8"/>
      <ProgressBar Value="62"/>
    </StackPanel>
  </Border>
  <Border Grid.Row="1" Grid.Column="1" Style="{StaticResource GjCard}" Margin="8,0,0,0">
    <StackPanel>
      <TextBlock Text="Files" Style="{StaticResource GjMuted}" Margin="0,0,0,8"/>
      <TextBlock Text="IMG_0001.jpg" Margin="0,4"/>
      <TextBlock Text="IMG_0002.jpg" Margin="0,4"/>
      <TextBlock Text="portrait.png" Margin="0,4"/>
    </StackPanel>
  </Border>
  <DockPanel Grid.Row="2" Grid.ColumnSpan="2" Margin="0,14,0,0" LastChildFill="False">
    <Button Content="Open…" DockPanel.Dock="Left"/>
    <Button Content="Cancel" IsEnabled="False" Margin="8,0,0,0" DockPanel.Dock="Left"/>
    <Button Content="▶  Process" Style="{StaticResource GjPrimaryButton}" DockPanel.Dock="Right"/>
  </DockPanel>
</Grid>
'@
$content = [Windows.Markup.XamlReader]::Parse($xaml.Replace("DICT", $dictUri))
$win = New-Object Windows.Window
$win.Title = "GlowJob WPF theme"; $win.Width = 640; $win.Height = 440
$win.Background = $content.Resources["GjBgBrush"]
$win.Foreground = $content.Resources["GjTextBrush"]
$win.FontFamily = $content.Resources["GjFont"]
$win.FontSize = 14
$win.Content = $content

if ($Shot) {   # render off-screen to a PNG (used by the repo's tests)
    $win.Left = -10000; $win.ShowInTaskbar = $false; $win.Show()
    $win.UpdateLayout()
    $w = [int]$content.ActualWidth + 32; $h = [int]$content.ActualHeight + 32
    $bmp = New-Object Windows.Media.Imaging.RenderTargetBitmap $w, $h, 96, 96, ([Windows.Media.PixelFormats]::Pbgra32)
    $bmp.Render($win.Content.Parent)
    $vis = New-Object Windows.Media.DrawingVisual
    $ctx = $vis.RenderOpen()
    $ctx.DrawRectangle($win.Background, $null, (New-Object Windows.Rect 0, 0, $w, $h))
    $ctx.DrawRectangle((New-Object Windows.Media.VisualBrush $content), $null, (New-Object Windows.Rect 16, 16, $content.ActualWidth, $content.ActualHeight))
    $ctx.Close()
    $bmp = New-Object Windows.Media.Imaging.RenderTargetBitmap $w, $h, 96, 96, ([Windows.Media.PixelFormats]::Pbgra32)
    $bmp.Render($vis)
    $enc = New-Object Windows.Media.Imaging.PngBitmapEncoder
    $enc.Frames.Add([Windows.Media.Imaging.BitmapFrame]::Create([Windows.Media.Imaging.BitmapSource]$bmp))
    $fs = [IO.File]::Create($Shot); $enc.Save($fs); $fs.Close()
    $win.Close()
} else {
    $win.ShowDialog() | Out-Null
}
