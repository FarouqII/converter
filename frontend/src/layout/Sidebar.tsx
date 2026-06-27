type Props = {
    currentPage: string;
    setCurrentPage: (
        page: string
    ) => void;
};

export default function Sidebar({
    currentPage,
    setCurrentPage
}: Props) {

    const pages = [
        "Convert",
        "PDF Tools",
    ];

    return (

        <div className="sidebar">
            {pages.map(page => (
                <button
                    className={`sidebar-btn${currentPage === page ? ' active' : ''}`}
                    key={page}
                    onClick={() =>
                        setCurrentPage(page)
                    }
                >
                    {page}
                </button>

            ))}

        </div>

    );

}