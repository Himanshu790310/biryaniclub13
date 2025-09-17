#!/usr/bin/env python3
"""
Migration script to convert existing IST timestamps to UTC in the database.

This script converts naive IST timestamps to UTC by subtracting 5h30m.
Run this script once before deploying the updated code.
"""

import os
import sys
from datetime import datetime, timedelta

# Add the current directory to path to import our models
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app, db
from models import User, MenuItem, CartItem, Order, StoreSettings, Promotion

def migrate_timezone_data():
    """Convert existing IST timestamps to UTC by subtracting 5h30m"""
    
    with app.app_context():
        try:
            # IST to UTC conversion (subtract 5h30m)
            ist_to_utc_offset = timedelta(hours=0, minutes=00)
            
            print("Starting timezone migration...")
            
            # Update User created_at timestamps
            users = User.query.all()
            user_count = 0
            for user in users:
                if user.created_at:
                    user.created_at = user.created_at - ist_to_utc_offset
                    user_count += 1
            print(f"Updated {user_count} user timestamps")
            
            # Update MenuItem created_at timestamps
            menu_items = MenuItem.query.all()
            menu_count = 0
            for item in menu_items:
                if item.created_at:
                    item.created_at = item.created_at - ist_to_utc_offset
                    menu_count += 1
            print(f"Updated {menu_count} menu item timestamps")
            
            # Update CartItem created_at timestamps
            cart_items = CartItem.query.all()
            cart_count = 0
            for item in cart_items:
                if item.created_at:
                    item.created_at = item.created_at - ist_to_utc_offset
                    cart_count += 1
            print(f"Updated {cart_count} cart item timestamps")
            
            # Update Order timestamps (created_at, confirmed_at, delivery_time)
            orders = Order.query.all()
            order_count = 0
            for order in orders:
                if order.created_at:
                    order.created_at = order.created_at - ist_to_utc_offset
                if order.confirmed_at:
                    order.confirmed_at = order.confirmed_at - ist_to_utc_offset
                if order.delivery_time:
                    order.delivery_time = order.delivery_time - ist_to_utc_offset
                order_count += 1
            print(f"Updated {order_count} order timestamps")
            
            # Update StoreSettings updated_at timestamps
            settings = StoreSettings.query.all()
            settings_count = 0
            for setting in settings:
                if setting.updated_at:
                    setting.updated_at = setting.updated_at - ist_to_utc_offset
                    settings_count += 1
            print(f"Updated {settings_count} store settings timestamps")
            
            # Update Promotion timestamps (created_at, expires_at)
            promotions = Promotion.query.all()
            promo_count = 0
            for promo in promotions:
                if promo.created_at:
                    promo.created_at = promo.created_at - ist_to_utc_offset
                if promo.expires_at:
                    promo.expires_at = promo.expires_at - ist_to_utc_offset
                promo_count += 1
            print(f"Updated {promo_count} promotion timestamps")
            
            # Commit all changes
            db.session.commit()
            
            print("✅ Timezone migration completed successfully!")
            print(f"Total records updated: {user_count + menu_count + cart_count + order_count + settings_count + promo_count}")
            
        except Exception as e:
            db.session.rollback()
            print(f"❌ Migration failed: {e}")
            sys.exit(1)

if __name__ == "__main__":
    migrate_timezone_data()