import { onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { BaseOptionComponent } from "@html_builder/core/base_option_component";

export class BlooTrueOption extends BaseOptionComponent {
    static id = "blootrue_option";
    static template = "blootrue.BlooTrueOption";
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

registry.category("website-options").add(BlooTrueOption.id, BlooTrueOption);
