// Test the stock Plasma script with all apps, fallbacks and an empty profile.
const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const source = fs.readFileSync(process.argv[2] || __dirname + "/dock.js", "utf8");

for (const installed of [null, ["firefox.desktop", "org.kde.kate.desktop"], []]) {
    const panels = [];
    let removed = false;
    vm.runInNewContext(source, {
        panels: () => [{screen: 0, remove(){ removed = true; }},
                       {screen: 1, remove(){ assert.fail("secondary panel removed"); }}],
        applicationExists: name => !installed || installed.includes(name),
        Panel: class {
            constructor(){ panels.push(this); this.screen = 0; this.items = []; }
            addWidget(id) {
                const item = {id, writeConfig(k,v){this[k]=v;}, reloadConfig(){}};
                this.items.push(item);
                return item;
            }
        }
    });
    const [dock, tray] = panels;
    assert.equal(removed, true);
    assert.equal(dock.location, "left");
    assert.equal(dock.lengthMode, "fit");
    assert.equal(dock.items[0].icon, process.argv[3] || "cx-splash");
    assert.equal(tray.items[0].id, "org.kde.plasma.systemtray");
    const pins = Array.from(dock.items[1].launchers);
    assert.equal(pins.length, installed ? installed.length : 11);
    if (installed?.length) assert.deepEqual(pins, ["applications:org.kde.kate.desktop","applications:firefox.desktop"]);
    if (!installed) {
        assert.equal(pins[0],"applications:org.kde.dolphin.desktop");
        assert.equal(pins.at(-1),"applications:systemsettings.desktop");
    }
}
console.log("Dock script passed three simulated Plasma profiles");
