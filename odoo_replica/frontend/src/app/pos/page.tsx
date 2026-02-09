"use client";

import { useState } from "react";
import { Search, ShoppingCart, User, X } from "lucide-react";

interface Product {
    id: number;
    name: string;
    price: number;
    image?: string;
}

const products: Product[] = [
    { id: 1, name: "Latte Macchiato", price: 4.50 },
    { id: 2, name: "Espresso", price: 2.50 },
    { id: 3, name: "Cappuccino", price: 3.80 },
    { id: 4, name: "Croissant", price: 2.20 },
    { id: 5, name: "Blueberry Muffin", price: 3.00 },
    { id: 6, name: "Apple Pie", price: 4.00 },
    { id: 7, name: "Cheesecake", price: 5.50 },
    { id: 8, name: "Hot Chocolate", price: 3.50 },
];

export default function PosPage() {
    const [cart, setCart] = useState<{ product: Product, qty: number }[]>([]);

    const addToCart = (product: Product) => {
        setCart(prev => {
            const idx = prev.findIndex(item => item.product.id === product.id);
            if (idx > -1) {
                const newCart = [...prev];
                newCart[idx].qty += 1;
                return newCart;
            }
            return [...prev, { product, qty: 1 }];
        });
    };

    const total = cart.reduce((acc, item) => acc + (item.product.price * item.qty), 0);

    return (
        <div className="flex h-full gap-6 text-white overflow-hidden -m-8 p-8 bg-[#0F0F12]">
            {/* Products Grid */}
            <div className="flex-1 flex flex-col gap-6 overflow-hidden">
                <header className="flex gap-4">
                    <div className="flex-1 relative">
                        <Search className="absolute left-4 top-1/2 -translate-y-1/2 text-white/20" />
                        <input type="text" placeholder="Search products..." className="w-full bg-white/5 border border-white/10 rounded-2xl py-3 pl-12 pr-4 text-lg focus:outline-none focus:border-odoo-teal transition-all" />
                    </div>
                    <div className="flex gap-2">
                        {["All", "Coffee", "Bakery", "Sweets"].map(cat => (
                            <button key={cat} className="px-6 py-2 glass rounded-2xl text-sm font-bold hover:bg-white/10 transition-all active:scale-95">{cat}</button>
                        ))}
                    </div>
                </header>

                <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4 overflow-auto pb-8 pr-2 scrollbar-hide">
                    {products.map(product => (
                        <button
                            key={product.id}
                            onClick={() => addToCart(product)}
                            className="glass p-4 rounded-3xl flex flex-col gap-4 text-left hover:bg-white/10 active:scale-95 transition-all border border-white/5"
                        >
                            <div className="aspect-square w-full rounded-2xl bg-gradient-to-br from-white/5 to-white/10 flex items-center justify-center text-4xl">
                                ☕
                            </div>
                            <div>
                                <div className="font-bold text-lg truncate">{product.name}</div>
                                <div className="text-odoo-teal font-black text-xl">${product.price.toFixed(2)}</div>
                            </div>
                        </button>
                    ))}
                </div>
            </div>

            {/* Cart Sidebar */}
            <div className="w-96 flex flex-col glass rounded-[40px] border border-white/10 overflow-hidden shadow-2xl">
                <div className="p-6 border-b border-white/10 flex justify-between items-center bg-white/5">
                    <h2 className="text-2xl font-black flex items-center gap-3">
                        <ShoppingCart className="text-odoo-teal" /> Order
                    </h2>
                    <button className="p-2 hover:bg-white/10 rounded-full transition-colors">
                        <User size={20} />
                    </button>
                </div>

                <div className="flex-1 overflow-auto p-6 space-y-4">
                    {cart.length === 0 ? (
                        <div className="h-full flex flex-col items-center justify-center text-white/20 gap-4">
                            <ShoppingCart size={48} />
                            <span className="font-bold">Your cart is empty</span>
                        </div>
                    ) : (
                        cart.map(item => (
                            <div key={item.product.id} className="flex justify-between items-center group">
                                <div className="flex flex-col">
                                    <span className="font-bold">{item.product.name}</span>
                                    <span className="text-xs text-white/40">{item.qty} x ${item.product.price.toFixed(2)}</span>
                                </div>
                                <div className="font-black">${(item.product.price * item.qty).toFixed(2)}</div>
                            </div>
                        ))
                    )}
                </div>

                <div className="p-8 space-y-6 bg-white/5 border-t border-white/10">
                    <div className="space-y-2">
                        <div className="flex justify-between text-white/60">
                            <span>Subtotal</span>
                            <span>${total.toFixed(2)}</span>
                        </div>
                        <div className="flex justify-between text-white/60">
                            <span>Tax (10%)</span>
                            <span>${(total * 0.1).toFixed(2)}</span>
                        </div>
                        <div className="flex justify-between text-3xl font-black mt-4">
                            <span>Total</span>
                            <span className="text-odoo-teal">${(total * 1.1).toFixed(2)}</span>
                        </div>
                    </div>

                    <button className="w-full py-5 bg-gradient-to-r from-odoo-teal to-teal-400 rounded-3xl font-black text-xl shadow-xl shadow-teal-500/20 active:scale-95 transition-all">
                        PAY NOW
                    </button>
                </div>
            </div>
        </div>
    );
}
