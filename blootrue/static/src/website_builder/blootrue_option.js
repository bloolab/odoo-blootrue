import { onWillStart } from "@odoo/owl";
import { BaseOptionComponent } from "@html_builder/core/utils";

export class BlooTrueOption extends BaseOptionComponent {
    static template = "blootrue.BlooTrueOption";
    static selector = ".s_blootrue";
    static dependencies = ["blootrueOption"];

    setup() {
        super.setup();
        this.state = { connected: false, account: "", widgets: [] };
        onWillStart(async () => {
            try {
                this.state = await this.dependencies.blootrueOption.fetchWidgets();
            } catch {
                // Not an editor, or the server could not answer: pasting still works.
            }
        });
    }
}
