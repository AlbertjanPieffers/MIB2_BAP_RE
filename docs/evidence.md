# Evidence policy

Configuration observed: enable and bus parameter occur in the supplied custom MIB STD2 Toolbox Green Engineering Menu files (author header: Olli). This is not an OEM wire definition.

External name match: independently published LSG reference, manually matched by function meaning. Source: https://github.com/MIGINC/BAP_RE/blob/main/docs/lsg/README.md (consulted 2026-12-04). External platform is retained; no external match is promoted to a local wire ID. Upstream project uses MIT; consult upstream for its license and detailed evidence.

String observed: exact ASCII identifier terminated by NUL, with file offset, not a decoded message. Version labels come from the earlier static extraction of firmware A and are not confirmed DF versions.

Future evidence: registration call with proven argument semantics, decoded capture with direction and platform, or bench test. Keep conflicting evidence rather than overwriting it.

Sources: user-supplied mainstd_bapcar_stdZR_36_default.tar.gz and BAP Files.zip; configuration files mibstd2-carBAPdeviceList.esd and mibstd2-carDeviceBUS.esd. No raw firmware or proprietary disassembly included. Review rights before public distribution.
