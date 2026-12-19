import { Plugin } from "@html_editor/plugin";
import { registry } from "@web/core/registry";
import { BuilderAction } from "@html_builder/core/builder_action";
import { before, SNIPPET_SPECIFIC_END } from "@html_builder/utils/option_sequence";
import { withSequence } from "@html_editor/utils/resource";
import { mountClass, parseWidget } from "@blootrue/interactions/embed";
import { BlooTrueOption } from "./blootrue_option";

/**
 * The BlooTrue Reviews block in the website builder (Odoo 19.0).
 *
 * The panel (blootrue_option.js) lists the connected account's widgets and
 * takes a pasted widget ID or embed code too. Either way the block stores
 * only the widget's mount class in data-bt-widget, after the same check the
 * live site makes (embed.js). This is the 19.0 copy (builder-19.0/ in the
 * source, put in place by build.sh); 19.0 declares options in JS, 20.0 in XML.
 */
export class BlooTrueOptionPlugin extends Plugin {
    static id = "blootrueOption";
    static shared = ["fetchWidgets"];
    resources = {
        builder_options: [withSequence(before(SNIPPET_SPECIFIC_END), BlooTrueOption)],
        builder_actions: { BlooTrueWidgetAction },
        clean_for_save_handlers: ({ root }) => this.cleanForSave(root),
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
