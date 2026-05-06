const Navbar = () =>{
    return (
        <nav className="flex items-center justify-between px-8 py-5 border-b border-gray-800">

        <h1 className="text-2xl font-bold">
            AI Health
        </h1>

        <div className="flex gap-6 text-gray-300">
            <button className="hover:text-white">Home</button>
            <button className="hover:text-white">Dashboard</button>
            <button className="hover:text-white">Reports</button>
        </div>

    </nav>
    )
}

export default Navbar;