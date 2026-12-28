# outlines only on the two best graphics levels
rep("function inkMat(w = .0042,","const INKS = [], inkOn = () => level < 2; // outlines are drawn on the two best graphics levels only: they cost a second drawing of every shape\nfunction inkMat(w = .0042,")
rep("m.customProgramCacheKey = () => 'ink' + w; return m;","m.customProgramCacheKey = () => 'ink' + w; m.visible = inkOn(); INKS.push(m); return m;")
rep("  GQ.value = level > 2 ? 1 : 0;\n","  GQ.value = level > 2 ? 1 : 0; for (const m of INKS) m.visible = inkOn();\n")
rep("const APP_VERSION = '25'","const APP_VERSION = '26'")
