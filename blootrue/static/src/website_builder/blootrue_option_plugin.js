import { Plugin } from "@html_editor/plugin";
import { registry } from "@web/core/registry";
import { BuilderAction } from "@html_builder/core/builder_action";
import { mountClass, parseWidget } from "@blootrue/interactions/embed";

/**
 * The BlooTrue Reviews block in the website builder (Odoo 20.0).
 *
 * The panel (blootrue_option.js) lists the connected account's widgets and
 * takes a pasted widget ID or embed code too. Either way the block stores
 * only the widget's mount class in data-bt-widget, after the same check the
 * live site makes (embed.js). Odoo 19.0 has its own copy of this folder
 * (builder-19.0/ in the source, written by build.sh).
 */
export class BlooTrueOptionPlugin extends Plugin {
    static id = "blootrueOption";
    static shared = ["fetchWidgets"];
    resources = {
        builder_actions: { BlooTrueWidgetAction },
        clean_for_save_processors: this.cleanForSave.bind(this),
    };

    async fetchWidgets() {
        if (!this.widgets) {
            this.widgets = this.services.orm.call("blootrue.connect", "list_widgets", []);
        }
        return this.widgets;
    }

    cleanForSave(root) {
        for (const el of root.querySelectorAll(".s_blootrue .s_blootrue_mount")) {
            el.replaceChildren();
        }
        return root;
    }
}

/**
 * Sets the block's widget from a pick (a mount class) or a paste (an ID or a
 * whole embed code). Anything that is not a widget clears it.
 */
export class BlooTrueWidgetAction extends BuilderAction {
    static id = "blootrueWidget";
    getValue({ editingElement }) {
        return editingElement.dataset.btWidget || "";
    }
    isApplied({ editingElement, value }) {
        return (editingElement.dataset.btWidget || "") === (value || "");
    }
    apply({ editingElement, value, params: { mainParam: label } = {} }) {
        const w = parseWidget(value);
        if (w) {
            editingElement.dataset.btWidget = mountClass(w);
            if (label) {
                editingElement.dataset.btLabel = label;
            } else {
                delete editingElement.dataset.btLabel;
            }
        } else {
            editingElement.dataset.btWidget = "";
            delete editingElement.dataset.btLabel;
        }
    }
}

registry.category("website-plugins").add(BlooTrueOptionPlugin.id, BlooTrueOptionPlugin);
