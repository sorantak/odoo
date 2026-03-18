from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    purchase_order_id = fields.Many2one('purchase.order', string='Purchase Order', copy=False)

    # Create PO
    def action_create_purchase_order(self):
        self.ensure_one()
        # 이미 PO가 있으면 그냥 열기
        if self.purchase_order_id:
            return self.action_open_purchase_order()

        po = self.env['purchase.order'].create({
            'partner_id': self.env.company.partner_id.id,
            'sale_order_id': self.id,
            'order_line': [
                (0, 0, {
                    'product_id': line.product_id.id,
                    'product_qty': line.product_uom_qty,
                    'product_uom_id': line.product_uom_id.id,
                    'price_unit': 0,
                    'date_planned': fields.Datetime.now(),
                    'name': line.name,
                })
                for line in self.order_line if line.product_id
            ],
        })
        self.purchase_order_id = po
        return self.action_open_purchase_order()

    # Open PO view
    def action_open_purchase_order(self):
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'purchase.order',
            'res_id': self.purchase_order_id.id,
            'view_mode': 'form',
        }
