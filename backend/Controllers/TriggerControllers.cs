using Microsoft.AspNetCore.Mvc;
using System.Diagnostics;

[ApiController]
[Route("api/[controller]")]
public class TriggerController : ControllerBase
{
    [HttpPost]
    public IActionResult Post()
    {
        var psi = new ProcessStartInfo("python", "scripts/transform_excel.py --input examples/input.xlsx --output examples/output.xlsx")
        {
            RedirectStandardOutput = true,
            UseShellExecute = false
        };
        var p = Process.Start(psi);
        p.WaitForExit();
        return Ok(new { status = "ok" });
    }
}
